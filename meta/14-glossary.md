# 14 — Glossary
Verified on: 2026-12-01 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (terms from the new modules and the December 2026 supplements added)

Each entry gives a term in plain words first, then precisely, with the evidence tag the home module gives it and a link to that module; where other modules define the same term, they are listed under Also in. The precise definitions are the same as in the modules. The Acronyms section at the end expands the abbreviations used across the modules.

A–Z index: [0–9](#0-9) · [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x) · [Y](#y) · [Z](#z)

## A

<a id="a-b-test"></a>
### A/B test
**In plain words:** A test that shows two versions to separate groups of people and compares which one works better.
**Precisely:** A Meta experiment that splits the audience into non-overlapping groups, each seeing a different version of one thing (a creative, an audience, a bid approach), and compares cost per result `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [06-creative](06-creative.md)

<a id="ab-test"></a>
### A/B test
**In plain words:** A test that shows two versions to separate groups of people and compares which one works better.
**Precisely:** A Meta experiment that splits the audience into non-overlapping groups, each seeing a different version of one thing (a creative, an audience, a bid approach), and compares cost per result `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Same definition as:** [A/B test](#a-b-test) · **Also in:** [06-creative](06-creative.md)

<a id="account-controls"></a>
### Account controls
**In plain words:** Rules set once for the whole ad account.
**Precisely:** Audience and placement limits (for example a minimum age, excluded locations, excluded placements) set in Advertising settings that apply to all active campaigns `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [05-audiences](05-audiences.md)

<a id="account-level-permission"></a>
### Account-level permission
**In plain words:** The creator approves the brand once, and the brand can then run partnership ads from that handle with no per-post permission, even before the creator posts.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="account-quality"></a>
### Account quality
**In plain words:** The area in Meta's tools that shows the health of an ad account and its assets, with any notices about problems.
**Precisely:** [A]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="accounts-centre"></a>
### Accounts Centre accounts
**In plain words:** The Meta account identities that Meta counts as people.
**Precisely:** The unit used for reach and frequency `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="account-spending-limit"></a>
### Account spending limit
**In plain words:** A lifetime cap on what an ad account can spend across all campaigns, set by an admin.
**Precisely:** When it is reached, all ads pause. [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="action-source"></a>
### Action source
**In plain words:** Where the action happened (website, app, shop, phone and so on)
**Precisely:** The required `action_source` field of a server event, with accepted values email, website, app, phone_call, chat, physical_store, system_generated, business_messaging and other `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="ad"></a>
### Ad
**In plain words:** One piece of advertising that a person sees: the picture or video, the text and the button.
**Precisely:** It is the lowest of the three levels of an Ads Manager campaign (the three levels are defined below), where the format, the creative and the identity (which Facebook Page and Instagram account represent the business) are chosen `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="ad-account"></a>
### Ad account
**In plain words:** The account that owns the campaigns and receives the bills.
**Precisely:** It is the object that holds campaigns, billing and the people who have a role on it `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="ad-auction"></a>
### Ad auction
**In plain words:** That is a very fast contest, run once for each place an ad could appear, between the ads that could be shown to that person.
**Precisely:** An auction runs each time an ad can be shown to a person; ads whose target audience includes that person are eligible to compete; billions of auctions run every day `[M]`. When an ad wins, it appears on the person's screen, and each such appearance is an impression. In plain words, an impression is one showing of an ad. Precisely, it is counted each time an ad first appears on a screen, with invalid (non-human) traffic excluded `[M]`.
**Home:** [01-system-model](01-system-model.md)

<a id="ad-code"></a>
### Ad code
**In plain words:** A code the creator shares; with it an advertiser can create an ad from any post, Story or Reel of that creator, and Meta makes an unpublished copy of the source post.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="ad-limit"></a>
### Ad limit
**In plain words:** The maximum number of ads, active or in review, that one Facebook Page can have running at once.
**Precisely:** The number of ads, active or in review, that one Facebook Page may have running; going over it blocks ads with error 3253001 `[M]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="ad-quality"></a>
### Ad quality
**In plain words:** This is how good the ad, and what happens after the click, is for the people who see it.
**Precisely:** It is a measure built from many sources, including feedback from people who view or hide the ad, detection of low-quality traits and the post-click experience `[M]`.
**Home:** [01-system-model](01-system-model.md)

<a id="ad-recall-lift"></a>
### Ad recall lift
**In plain words:** An Ads Manager estimate of how many extra people remember seeing the ad.
**Precisely:** It is still in development and may be imprecise. [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="ad-review"></a>
### Ad review
**In plain words:** The check an ad passes before and after it goes live.
**Precisely:** Automated review (with human reviewers training it and checking some cases) of the image, video, text, targeting and destination, typically completed within 24 hours `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="ad-scheduling"></a>
### Ad scheduling
**In plain words:** The other limits the hours the ads run.
**Precisely:** Controls the hours and days ads can run and works only with lifetime budgets `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="ads-cli"></a>
### Ads CLI
**In plain words:** A terminal program that authenticates with a system user access token and calls the Marketing API; creations start PAUSED.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="ad-set"></a>
### Ad set
**In plain words:** The middle box that decides who sees the ads, where, when and for how much.
**Precisely:** It is the middle level, where audience, placements, budget and schedule are set `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="ad-set-budget"></a>
### Ad set budget
**In plain words:** A separate pot for each ad set.
**Precisely:** A daily or lifetime budget set on each ad set; each ad set spends only its own `[M]`. Practitioners call it ABO `[P]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="ad-set-budget-sharing"></a>
### Ad set budget sharing
**In plain words:** Letting ad sets that have their own budgets lend each other a little money.
**Precisely:** Ad set budget sharing lets an ad set share up to 20% of its daily budget with other ad sets in the same campaign, for campaigns that do not use a campaign budget `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="ads-manager"></a>
### Ads Manager
**In plain words:** The web tool where campaigns are created, edited and read.
**Precisely:** It is Meta's campaign tool; it presents campaigns, ad sets and ads as three levels of one table `[M]` `(UI)`.
**Home:** [00-foundations](00-foundations.md)

<a id="ads-mcp-server"></a>
### Ads MCP server
**In plain words:** A connection (MCP stands for Model Context Protocol, a standard way for AI tools to reach outside services) that lets an AI assistant outside Meta read and change your ad account.
**Precisely:** Meta's server at mcp.facebook.com/ads, announced in open beta on 29 April 2026, with tools for reporting, creating and editing ads, catalogues, signals and tests `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="advanced-matching"></a>
### Advanced matching
**In plain words:** Letting the Pixel also send scrambled contact details it finds or is given.
**Precisely:** A Pixel feature, automatic or manual, that passes customer information parameters (such as email and phone) with events; the equivalent on the server side is the `user_data` object `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="advantage"></a>
### Advantage+
**In plain words:** Meta's family of automated settings.
**Precisely:** A Sales, Leads or App promotion campaign is labelled Advantage+ when Advantage+ campaign budget, Advantage+ audience and Advantage+ placements are all on `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="advantage-plus"></a>
### Advantage+
**In plain words:** Meta's name for letting the system make a decision for you.
**Precisely:** The prefix is used for several different things: an Advantage+ campaign (a Sales, Leads or App promotion campaign with three automations switched on), and settings or formats such as Advantage+ audience, Advantage+ placements, Advantage+ campaign budget, Advantage+ creative and Advantage+ catalog ads `[M]` `[P]`. Only the campaign types are "Advantage+ sales", "Advantage+ leads" and "Advantage+ app" campaigns.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="advantage-plus-audience"></a>
### Advantage+ audience
**In plain words:** Letting Meta find the people, using your input as a hint rather than a fence.
**Precisely:** The advertiser gives audience controls (hard limits the system will not cross: location, minimum age, excluded custom audiences, language, and any account-level controls) and optional audience suggestions (custom audiences, lookalikes, age range, gender, detailed targeting), which are starting hints; the system delivers to matching people first and goes beyond them when it predicts better results `[M]`. Full treatment in 05-audiences.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="advantage-audience"></a>
### Advantage+ audience
**In plain words:** Meta's automated audience setting: you give hints and limits, and Meta finds the people to show ads to.
**Precisely:** Meta's AI-driven audience setting in which the advertiser supplies controls and suggestions and Meta finds the audience, which Meta says can lower cost per result `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="advantage-campaign"></a>
### Advantage+ campaign
**In plain words:** Meta's name for letting the system make a decision for you.
**Precisely:** The prefix is used for several different things: an Advantage+ campaign (a Sales, Leads or App promotion campaign with three automations switched on), and settings or formats such as Advantage+ audience, Advantage+ placements, Advantage+ campaign budget, Advantage+ creative and Advantage+ catalog ads `[M]` `[P]`. Only the campaign types are "Advantage+ sales", "Advantage+ leads" and "Advantage+ app" campaigns.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Same definition as:** [Advantage+](#advantage-plus)

<a id="advantage-campaign-budget"></a>
### Advantage+ campaign budget
**In plain words:** Whether one pot of money is set for the whole campaign and shared out by the system, or each ad set gets its own.
**Precisely:** With Advantage+ campaign budget (developer pages: Advantage campaign budget; formerly campaign budget optimisation) the budget and one bid strategy are set at campaign level and Meta distributes the money across ad sets in real time; otherwise each ad set has its own ad set budget `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="dynamic-ad"></a>
### Advantage+ catalog ad
**In plain words:** It is an ad whose products Meta picks per person from your catalog.
**Precisely:** One product with three names: "dynamic ads" (old), "Advantage+ catalog ads" (developer pages and most practitioners), and "ads showing product media" (the current Help Centre wording) `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="advantage-creative"></a>
### Advantage+ creative
**In plain words:** Meta's set of automatic changes to your images, video and text.
**Precisely:** When turned on it optimises images and videos into versions the audience is more likely to interact with, and shows each person the variation most likely to get a response `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="advantage-detailed-targeting"></a>
### Advantage+ detailed targeting
**In plain words:** A setting that lets ads reach people beyond the interests you picked, when Meta expects good results from them.
**Precisely:** Advantage+ detailed targeting is the expansion that shows ads beyond the options you chose to additional people Meta believes are likely to get more or cheaper results, applying to detailed targeting only, not to location, age or gender `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="advantage-leads"></a>
### Advantage+ leads
**In plain words:** The automated way to run a Leads campaign.
**Precisely:** A Leads campaign with Meta's automation on for audience, placements, budget and creative, which is what Ads Manager starts when you begin a Leads campaign (an April 2026 notice on Meta's page) `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="advantage-lookalike"></a>
### Advantage+ lookalike
**In plain words:** A setting where the source audience guides who sees the ads, and Meta may reach people outside the chosen percentage.
**Precisely:** Advantage+ lookalike is the setting under which the source guides delivery and the system may deliver outside the chosen percentage `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="advantage-placements"></a>
### Advantage+ placements
**In plain words:** You let Meta's delivery system choose among all eligible placements.
**Precisely:** This is the name that replaced "automatic placements", and Meta recommends it. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="advertiser"></a>
### Advertiser
**In plain words:** The business or person who pays to show ads.
**Precisely:** It is the party that holds the ad account, accepts Meta's advertising rules and is responsible for the ads `[M]` (Meta states that advertisers must understand and comply with its Advertising Standards (Meta's published rules on what an ad may contain), Terms of Service and local law)
**Home:** [00-foundations](00-foundations.md)

<a id="advertising-levels"></a>
### Advertising levels
**In plain words:** The three layers of an ad account: the campaign (the objective), the ad set (audience, placements, budget, schedule) and the ad (the creative people see).
**Precisely:** Placements are set at the ad set, so every ad in it shares them. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="advertising-standards"></a>
### Advertising Standards
**In plain words:** Meta's rulebook for what an ad may say and show.
**Precisely:** The set of policies that every ad is checked against, alongside Meta's Community Standards and Commerce Policies `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="ad-volume"></a>
### Ad volume
**In plain words:** The number of ads running at the same time.
**Precisely:** `[M]`
**Home:** [01-system-model-update](01-system-model-update.md)

<a id="aem-view-through"></a>
### AEM view-through
**In plain words:** Crediting an install to an ad someone saw but did not tap, counting events within 1 day after an impression.
**Precisely:** `[M]` `[P]`
**Home:** [09-app-update](09-app-update.md)

<a id="agent-budget"></a>
### Agent budget
**In plain words:** A ceiling on how much the agent may be used, counted in tokens or AI turns over a time window.
**Precisely:** It is not an Ads Manager budget. `[M]`
**Home:** [00-foundations-update](00-foundations-update.md)

<a id="agentic"></a>
### Agentic
**In plain words:** Describes software that takes steps on its own rather than just replying.
**Precisely:** [I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="aggregated-event-measurement"></a>
### Aggregated Event Measurement
**In plain words:** Meta's own privacy-limited way of measuring conversions from people on iOS 14 and later (tied to the iOS 14.5 tracking prompt) who did not allow tracking.
**Precisely:** It measures web and app events from those people; for apps it is integrated through the Facebook SDK for iOS `[M]`. An iOS 14+ campaign uses either AEM or SKAdNetwork as its attribution method, not both `[M]`. Its rules have changed over time: for web, the eight-event prioritisation is no longer required for conversion optimisation, the Aggregated Event Measurement tab was removed from Events Manager (Meta's tool for pixels, app events and data sources), and domain verification is not required for event configuration; and it now also covers app promotion campaigns, in a gradual rollout `[M]`.
**Home:** [09-app](09-app.md) · **Also in:** [02-signals](02-signals.md)

<a id="ai-agent"></a>
### AI agent
**In plain words:** A program driven by an AI model that decides which actions to take instead of only answering; it can call anything its granted permissions allow, without asking first.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="ai-info-label"></a>
### AI info label
**In plain words:** A small public note that an ad used Meta's generative tools.
**Precisely:** Ads created or significantly edited with certain Meta generative creative features may show "AI info" in the About this ad menu or next to the "Ad" label `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="allowlist"></a>
### Allowlist
**In plain words:** The list of test consumers the agent answers while `ai_audience` is `ALLOWLISTED_ONLY`.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="amount-spent"></a>
### Amount spent
**In plain words:** The approximate total money spent so far.
**Precisely:** Amount spent is the approximate total spent so far `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="appeal"></a>
### Appeal
**In plain words:** Asking Meta to look again at a rejection or restriction.
**Precisely:** A request made from Business Support Home; for account restrictions only an admin can make it `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="appendattribution"></a>
### AppendAttribution
**In plain words:** A Conversions API event, named exactly `AppendAttribution`, that your own attribution pipeline sends after an original event such as a Purchase or an Install.
**Precisely:** [M]
**Home:** [02-signals-update](02-signals-update.md)

<a id="app-event"></a>
### App event
**In plain words:** Something a person does inside your app that you want to count, such as buying, finishing a tutorial or reaching a level.
**Precisely:** Meta defines app events as actions in an app, such as a purchase or a level achieved `[M]`. They come in three kinds: standard events (names Meta predefines), custom events (names you choose) and automatically logged events; Meta's kit logs installs, app launches and in-app purchases unless you disable that `[M]`.
**Home:** [09-app](09-app.md)

<a id="app-event-optimisation"></a>
### App event optimisation
**In plain words:** A setting that asks Meta to find people likely to take a chosen action inside your app.
**Precisely:** App event optimisation (AEO) asks Meta to find people likely to take a chosen in-app action.
**Home:** [09-app](09-app.md)

<a id="app-events-api"></a>
### App Events API
**In plain words:** Meta's older programming interface that lets an app's server send in-app events to Meta, no longer recommended for new integrations.
**Precisely:** `[M]`
**Home:** [09-app-update](09-app-update.md)

<a id="app-install"></a>
### App install
**In plain words:** Someone putting your app on their phone because of your ad.
**Precisely:** Meta's "Mobile app installs" metric counts attributed installs only if the app is registered with Meta, the software kit described below is correctly implemented and the app is connected to the ad account; if any of the three is missing, the campaign optimises for link clicks and the install metric shows zero `[M]`. How Meta decides that an install has happened (first open, store confirmation) is not stated in the sources read.
**Home:** [09-app](09-app.md)

<a id="app-promotion"></a>
### App promotion
**In plain words:** The campaign goal of getting people to install an app or take an action inside it.
**Precisely:** App promotion is the objective for getting people to install an app or take an in-app action.
**Home:** [09-app](09-app.md)

<a id="app-tracking-transparency"></a>
### App Tracking Transparency
**In plain words:** The permission pop-up Apple made apps show on iPhones, asking whether the app may follow the person across other companies' apps and websites.
**Precisely:** Meta says Apple's policy prohibits certain data collection and sharing unless the person gave ATT permission, which can limit ad personalisation and performance reporting for app and web conversion events `[M]`. Meta's pages tie its iOS changes to people on iOS 14.5 and later `[M]`.
**Home:** [09-app](09-app.md) · **Also in:** [13-policy-privacy](13-policy-privacy.md)

<a id="aspect-ratio"></a>
### Aspect ratio
**In plain words:** How wide the media is compared with how tall.
**Precisely:** Width to height; Meta's labels are 1.91:1 and 16:9 (horizontal), 1:1 (square), 4:5 and 9:16 (vertical), and 2:3 appears in some tables `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="asynchronous-report"></a>
### Asynchronous report
**In plain words:** A job you submit, then check on for status, then fetch when ready; it suits large data.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="attribution"></a>
### Attribution
**In plain words:** Deciding which ad gets the credit for a conversion.
**Precisely:** The set of rules that links a conversion (such as a purchase) to an earlier ad interaction by a person, so that the conversion is counted as a result of the ad `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="attribution-model"></a>
### Attribution model
**In plain words:** Which style of credit-giving is used.
**Precisely:** An ad set can use a standard model (credit by the chosen windows), an incremental model (credit by Meta's prediction of what the ad caused) or a custom model (credit from a connected partner's analytics data) `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="attribution-setting"></a>
### Attribution setting
**In plain words:** The rule you pick for how long after which kind of ad contact a purchase still counts.
**Precisely:** An ad set's attribution setting tells Meta which conversions to count and optimise for, by how long after which kind of interaction they happened `[M]`. Meta lists click-through 1-day or 7-day, view-through 1-day and engage-through 1-day as the options (as of November 2026) `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [04-bidding-budget](04-bidding-budget.md)

<a id="attribution-window"></a>
### Attribution window
**In plain words:** The number of days a purchase can come after the ad contact and still be credited.
**Precisely:** The time limit that goes with each kind of interaction, for example 7 days after a click or 1 day after an impression `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="auction"></a>
### Auction
**In plain words:** The contest Meta runs for each chance to show an ad.
**Precisely:** Meta runs an auction among eligible ads and shows the one with the highest total value `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="auction-buying"></a>
### Auction buying
**In plain words:** Your ad competes with other advertisers' ads in the live auction, so price and delivery vary from moment to moment; it gives only a daily reach prediction.
**Precisely:** [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="audience"></a>
### Audience
**In plain words:** A group of people an ad is allowed to reach, defined by your settings, your data or Meta's modelling.
**Precisely:** A group of Accounts Centre accounts (Meta's unit for "people") defined by your settings, your data, or Meta's modelling `[M]`.
**Home:** [05-audiences](05-audiences.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="audience-control"></a>
### Audience control
**In plain words:** A fence.
**Precisely:** An audience setting the system will not cross when Advantage+ audience is on: locations, minimum age, custom audiences to exclude and languages (plus any account-level controls) `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="audience-fatigue"></a>
### Audience fatigue
**In plain words:** The drop in response when people have seen the same ad too often.
**Precisely:** Meta's sign is results falling as frequency rises. [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="audience-network"></a>
### Audience Network
**In plain words:** The set of partner apps outside Meta's own apps where Meta ads can also run.
**Precisely:** It cannot be used alone. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="audience-segment"></a>
### Audience segment
**In plain words:** A label for how close a person already is to your business.
**Precisely:** Meta reports sales results split into new audiences, engaged audiences and existing customers; the advertiser defines the engaged and existing groups from its own custom audiences, and everyone else counts as new `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="audience-segments"></a>
### Audience segments
**In plain words:** Groups such as engaged people, existing customers and new people, which you define from your own custom audiences.
**Precisely:** Audience segments (engaged, existing customers, new), which the advertiser defines from custom audiences `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="audience-suggestion"></a>
### Audience suggestion
**In plain words:** A hint you give Meta, such as an interest or a lookalike, about who to show ads to first.
**Precisely:** An input (custom audiences to include, lookalikes, age range, gender, detailed targeting) that tells the system where to deliver first but does not stop it delivering elsewhere when it predicts better results `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="automated-rule"></a>
### Automated rule
**In plain words:** A standing instruction that Meta carries out for you when a condition is met.
**Precisely:** An automated rule is an account-level object with conditions and an action (turn off or on, notify, adjust budget, adjust a manual bid), checked on a schedule or, through the API, triggered by changes `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="average-order-value"></a>
### Average order value
**In plain words:** The average amount a customer spends each time they order.
**Precisely:** The average amount a customer pays per order.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [11-diagnostics](11-diagnostics.md)

<a id="awareness"></a>
### Awareness
**In plain words:** The objective for campaigns meant to be seen and remembered, not to produce a click, lead or sale.
**Precisely:** It is one of six simplified objectives and replaces the older brand awareness, reach, video views and store traffic objectives. [I][M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

## B

<a id="batch-api"></a>
### Batch API
**In plain words:** It is a way for software to send item changes straight to Meta without waiting for a scheduled file fetch.
**Precisely:** The Catalog Items Batch API (`items_batch`) takes create, update and delete requests for many items in one call `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="batch-request"></a>
### Batch request
**In plain words:** One call that bundles several separate requests to the server.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="bid"></a>
### Bid
**In plain words:** The price you are willing to put on what you want.
**Precisely:** The bid is the amount you will pay for the desired outcome, set directly or through a bid strategy; the bid that wins may be lower than the maximum you set `[M]`. In the developer terms, bid_amount is the amount you will spend to acquire one event of the chosen optimisation goal `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="bid-cap"></a>
### Bid cap
**In plain words:** A ceiling on what the system may bid.
**Precisely:** A bid cap is the highest bid the system may place in any auction; it limits the bid per estimated action, not the cost per result you end up paying `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="bid-multiplier"></a>
### Bid multiplier
**In plain words:** An older feature that value rules replaced.
**Precisely:** The older feature that [value rule](14-glossary.md#value-rule) replaces; the module does not describe it further.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="bid-pacing"></a>
### Bid pacing
**In plain words:** Changing the bid as conditions change.
**Precisely:** The system adjusts your bid, or which auctions it enters, based on how much budget and time is left for the ad set `[M]`.
**Home:** [01-system-model](01-system-model.md)

<a id="bid-strategy"></a>
### Bid strategy
**In plain words:** The instruction that says how the system should turn your goal into bids.
**Precisely:** A bid strategy is the ad set (or, with Advantage+ campaign budget, campaign) setting that controls how spend on the optimisation event is managed `[M]`. Meta groups the strategies into spend-based (highest volume, highest value), goal-based (cost per result goal, ROAS goal) and manual (bid cap) `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="block-list"></a>
### Block list
**In plain words:** A list of publishers or content where you do not want ads to appear.
**Precisely:** [I]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="brand"></a>
### Brand
**In plain words:** The business whose product, service or name is featured and which wants to run ads from the content.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="branded-content"></a>
### Branded content
**In plain words:** Content a creator or publisher posts when value is exchanged with a business partner; the business-partner tag is required, and the post must be made with the branded content tool.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="brand-lift"></a>
### Brand Lift
**In plain words:** A controlled survey experiment that polls a test group and a held-out control group and reports the difference as the lift.
**Precisely:** [M]
**Home:** [20-awareness-reach](20-awareness-reach.md) · **Also in:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="brand-safety"></a>
### Brand safety
**In plain words:** The baseline Meta applies to all ads.
**Precisely:** Community Standards and Monetisation Policies decide what content can carry ads at all. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="brand-suitability"></a>
### Brand suitability
**In plain words:** The optional layer you adjust, covering content that is allowed to carry ads but may not fit your brand.
**Precisely:** [I]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="breakdown"></a>
### Breakdown
**In plain words:** The setting that splits a metric by a dimension, so one total becomes several rows.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="break-even-cpa"></a>
### Break-even CPA
**In plain words:** A cost-per-purchase figure that the modules work out in their worked examples.
**Precisely:** The modules give no definition; in their worked examples it is computed as, for example, break-even CPA = 80 × 0.30 = USD 24.00 `[I]`.
**Home:** [00-foundations](00-foundations.md)

<a id="break-even-roas"></a>
### Break-even ROAS
**In plain words:** The return on ad spend at which an ad just pays for itself.
**Precisely:** The ROAS at which an ad pays for itself, 1 divided by the gross margin `[S]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="broad-targeting"></a>
### Broad targeting
**In plain words:** Giving the system only the basic boundaries and letting it find people.
**Precisely:** Meta's "broad" approach is basic restrictions such as demographics or location with the delivery system finding matching people, as opposed to the "specific" approach of audiences built from your own data `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="budget"></a>
### Budget
**In plain words:** How much you are willing to spend.
**Precisely:** It is the amount you allocate to display ads, a cost-control tool set at campaign or ad set level `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="budget-pacing"></a>
### Budget pacing
**In plain words:** Not spending the whole budget at once.
**Precisely:** Works at campaign level when Advantage+ campaign budget is on (a setting where one budget at campaign level is distributed across ad sets), otherwise at ad set level `[M, 2026-06-26]`.
**Home:** [01-system-model](01-system-model.md)

<a id="budget-scheduling"></a>
### Budget scheduling
**In plain words:** One raises your budget for chosen high-demand periods.
**Precisely:** Adds a higher budget for defined periods and works only with daily budgets.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="business-agent"></a>
### Business Agent
**In plain words:** Meta's AI agent that answers customers on a WhatsApp Business phone number or an Instagram business account; it is separate from the ads tools.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="business-partner"></a>
### Business partner
**In plain words:** The account the creator tags in the post.
**Precisely:** Pages written for creators call the brand the business partner, and pages written for advertisers call the creator the partner, so check whose page you are reading. [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="business-portfolio"></a>
### Business portfolio
**In plain words:** The folder that holds everything the business owns on Meta.
**Precisely:** It is the container that brings an organisation's Facebook Pages, Instagram profiles, ad accounts, apps and Meta pixels together, managed with Meta Business Suite `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="business-support-home"></a>
### Business Support Home
**In plain words:** The screen where Meta shows account problems and lets you appeal.
**Precisely:** The Meta page showing the status of ad accounts and portfolios, rejected ads and the review request buttons `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="business-tools"></a>
### Business Tools
**In plain words:** Meta's measurement products for websites and apps.
**Precisely:** The Pixel, the SDK and the Conversions API `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [13-policy-privacy](13-policy-privacy.md)

<a id="business-tools-terms"></a>
### Business Tools Terms
**In plain words:** The contract you accept by using those tools.
**Precisely:** Meta's published terms (current page undated) saying what you may and may not send, what Meta may do with it, and what notice you owe your visitors `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="business-verification"></a>
### Business verification
**In plain words:** The check that a business is the legal entity it says it is, needed for certain advertising, developer, billing and spending features.
**Precisely:** [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="buying-type"></a>
### Buying type
**In plain words:** How Meta charges and delivers for a campaign.
**Precisely:** The auction buying type is the usual one, and reservation is the reach-and-frequency type `[M]`.
**Home:** [00-foundations](00-foundations.md)

## C

<a id="cac"></a>
### CAC (customer acquisition cost)
**In plain words:** The marketing spend needed to win one new customer.
**Precisely:** Marketing spend divided by the customers it won; new-customer acquisition cost (nCAC) counts only first-time buyers in the denominator `[P]`.
**Home:** [10-measurement](10-measurement.md)

<a id="call-ad"></a>
### Call ad
**In plain words:** An ad that makes the phone ring.
**Precisely:** An ad with a Call now button whose calls Meta optimises toward calls of at least 60 seconds `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="call-to-action"></a>
### Call to action
**In plain words:** The button on the ad, such as Learn more or Shop now.
**Precisely:** Meta advises including an explicit one to improve results. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="campaign"></a>
### Campaign
**In plain words:** The top box: one goal and its overall settings.
**Precisely:** It is the top level of the three-level hierarchy, where the objective and the buying type are set `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="campaign-budget"></a>
### Campaign budget
**In plain words:** One pot of money for the whole campaign that Meta splits across the ad sets.
**Precisely:** A single budget set at campaign level that Meta distributes in real time to the ad sets with the best opportunities `[M]`. Practitioners call it CBO (campaign budget optimisation) `[P]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="campaign-spending-limit"></a>
### Campaign spending limit
**In plain words:** An adjustable cap on the total one campaign can spend.
**Precisely:** When it is reached, every ad set and ad in that campaign stops. [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="cash-on-delivery"></a>
### Cash on delivery
**In plain words:** The buyer pays the courier in cash when the parcel arrives, so an order can be placed and then refused at the door.
**Precisely:** A payment arrangement in which payment is collected at delivery; for advertising it means that a Purchase event counts a placed order, and Meta documents no way to reverse that event when the order is refused or cancelled `[M]` `[I]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [17-project-runbook](17-project-runbook.md)

<a id="catalog"></a>
### Catalog
**In plain words:** It is the list of products Meta shows ads from.
**Precisely:** It is the container, held in Meta's tool Commerce Manager, of the items that ads and Shops draw from; Meta chooses which items to show each person using events sent by the Pixel or the app software development kit (SDK) `[M]`. The catalog type (Products, Travel, Automotive and others) is chosen at creation and cannot be changed afterwards `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="match-rate"></a>
### Catalog match rate
**In plain words:** It is the share of your product events that Meta can tie to a product in the list.
**Precisely:** It is the share of product events (ViewContent, AddToCart, Purchase) whose content IDs match an item in the catalog, over the last 28 days with up to 48 hours' delay `[M]`. It is a different thing from Event Match Quality, which scores customer-data matching (02-signals).
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="catalog-match-rate"></a>
### Catalog match rate
**In plain words:** It is the share of your product events that Meta can tie to a product in the list.
**Precisely:** It is the share of product events (ViewContent, AddToCart, Purchase) whose content IDs match an item in the catalog, over the last 28 days with up to 48 hours' delay `[M]`. It is a different thing from Event Match Quality, which scores customer-data matching (02-signals).
**Home:** [07-catalog-commerce](07-catalog-commerce.md) · **Same definition as:** [Catalog match rate](#match-rate)

<a id="circumvention"></a>
### Circumvention
**In plain words:** Trying to get around an enforcement action, for example by opening a new account.
**Precisely:** Creating accounts or moving assets to evade a restriction, which Meta treats as a violation in itself `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="class-certification"></a>
### Class certification
**In plain words:** A court's decision that many people can sue together as one group.
**Precisely:** A procedural ruling, not a finding of liability `[P]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="click"></a>
### Click
**In plain words:** Any tap on the ad.
**Precisely:** The number of clicks, taps or swipes on an ad, including clicks on links, reactions, comments, shares and clicks to expand media `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="click-id"></a>
### Click ID
**In plain words:** A code Meta adds to the link when someone clicks your ad, which lets you tell Meta later that this visit came from that click.
**Precisely:** The `fbclid` URL parameter, which Meta generates when a person clicks an ad on Facebook or Instagram; its stored form is the `fbc` value `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="click-through"></a>
### Click-through attribution
**In plain words:** Counting only clicks that take the person to your destination, within a set number of days.
**Precisely:** Since Meta's change announced on 3 March 2026 it counts only link clicks (clicks that take the person to the destination) for website and in-store conversions, within 1 or 7 days `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="click-to-message"></a>
### Click-to-message
**In plain words:** An ad whose button opens a chat with the business.
**Precisely:** An ad that sends people into a one-to-one conversation with the business on Messenger, Instagram or WhatsApp `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="collaborative-ads"></a>
### Collaborative ad
**In plain words:** It is a brand advertising products on a retailer's site, using the retailer's catalog and tracking.
**Precisely:** The retailer shares a catalog segment (part of its catalog) with the brand, which runs Advantage+ catalog ads against it `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="commerce-manager"></a>
### Commerce Manager
**In plain words:** It is Meta's screen for managing catalogs and shops.
**Precisely:** It is the Meta tool where catalogs, data sources, product sets, diagnostics and shop settings live `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="commercial-terms"></a>
### Commercial Terms
**In plain words:** The two main contracts under which you buy ads.
**Precisely:** The Commercial Terms (effective date 6 March 2024) govern business customers' use of Meta products `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="concept"></a>
### Concept
**In plain words:** The underlying idea of an ad: what it argues and from which angle.
**Precisely:** A practitioner term, not a Meta one. One vendor defines concept diversity by emotional angle (for example problem-focused, social proof, contrarian, storytelling) and says the same angle shown as video, static image and carousel is not a new concept `[P]`.
**Home:** [06-creative](06-creative.md)

<a id="confidence-level"></a>
### Confidence level
**In plain words:** How unlikely it is that a result came from chance; 95% is the usual bar.
**Precisely:** [P]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="configuration-version"></a>
### Configuration version
**In plain words:** A saved, unchangeable snapshot of the agent's instructions; the phone number serves one version, and editing creates a new one.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="connector"></a>
### Connector
**In plain words:** Two meanings. "Ads AI connectors" are the ads MCP server and the Ads CLI, which let an outside AI manage ads.
**Precisely:** A Business Agent connector is a stored link from the Business Agent to your own HTTP API or remote MCP server, where the agent is the client. [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="consent"></a>
### Consent
**In plain words:** A visitor's informed agreement to tracking.
**Precisely:** Where the law requires informed consent for cookies (Meta's example is the EU), the advertiser must make sure, in a verifiable way, that people consent before Meta cookies are stored or read `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [02-signals](02-signals.md)

<a id="consolidation"></a>
### Consolidation
**In plain words:** Running fewer, larger pieces instead of many small ones.
**Precisely:** Combining ad sets (and campaigns) that share an objective, audience or creative so that each has enough results to learn; Meta's stated position `[M]`. Liquidity is Meta's word for the system having many options to choose among, which these combinations are meant to increase `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="content-discovery"></a>
### Content Discovery
**In plain words:** The API (a way for software to talk to Meta) that lists partnership content a brand can use; it replaces the older Facebook-only and Instagram-only endpoints.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="content-id"></a>
### Content ID
**In plain words:** It is the product code a website event reports.
**Precisely:** It is the value in the `content_ids` (or `contents`) parameter of a Pixel event; it must exactly match a catalog `id` (or an `item_group_id` when `content_type` is `product_group`) `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="content-lists-api"></a>
### Content Lists API
**In plain words:** The programming interface for lists of content kept in the Partnership Ads Hub.
**Precisely:** `[M]` `[I]`
**Home:** [00-foundations-update](00-foundations-update.md)

<a id="contribution-margin"></a>
### Contribution margin
**In plain words:** What is left from a sale after the costs that vary with each sale.
**Precisely:** Practitioners use it for revenue minus variable costs such as product cost, shipping and fees; the sources read do not say whether the benchmarks quoted here are measured before or after advertising cost `[P]`.
**Home:** [10-measurement](10-measurement.md)

<a id="conversation"></a>
### Conversation
**In plain words:** A chat that began because of the ad.
**Precisely:** The count of people who start a conversation with the business after at least seven days of inactivity, attributed to the ads; WhatsApp counts only chats started from a click on the ad `[M]`. (This is Meta's reporting term; WhatsApp billing uses a different unit.9.)
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="conversation-turn"></a>
### Conversation turn
**In plain words:** One round of a chat, a record holding the turn's timing, status and the model and tool-call steps the agent ran before responding.
**Precisely:** `[M]`
**Home:** [13-policy-privacy-update](13-policy-privacy-update.md)

<a id="conversion"></a>
### Conversion
**In plain words:** A valuable thing a person does after seeing or clicking an ad, such as buying, signing up or installing an app.
**Precisely:** A conversion is an action that a data source records and sends to Meta; a standard event is one of the action types Meta names (for example Purchase, Lead, Add to cart) `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="conversion-leads"></a>
### Conversion leads
**In plain words:** Asking Meta to find people who will go on to be good leads, not just people who fill in a form.
**Precisely:** An optimisation that uses funnel-stage events sent back from the CRM through the Conversions API; Ads Manager calls the goal "Maximise number of qualified leads", the developer pages call it "conversion leads" and the API goal is `QUALITY_LEAD` `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="conversion-leads-app"></a>
### Conversion Leads app
**In plain words:** A free add-on installed inside Salesforce that reports what happened to each lead so the ad system can learn which leads become customers.
**Precisely:** `[M]`
**Home:** [00-foundations-update](00-foundations-update.md)

<a id="conversion-leads-optimisation"></a>
### Conversion leads optimisation
**In plain words:** Asking Meta to find people who will go on to be good leads, not just people who fill in a form.
**Precisely:** An optimisation that uses funnel-stage events sent back from the CRM through the Conversions API; Ads Manager calls the goal "Maximise number of qualified leads", the developer pages call it "conversion leads" and the API goal is `QUALITY_LEAD` `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md) · **Same definition as:** [Conversion leads](#conversion-leads)

<a id="conversion-lift"></a>
### Conversion Lift
**In plain words:** Meta's test that withholds ads from a control group and compares its conversions with the group that saw the ads.
**Precisely:** Meta's randomised experiment in which a control group is withheld from the ads and conversions are compared `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="conversion-lift-study"></a>
### Conversion lift study
**In plain words:** A test that compares a group shown the ads with a comparable held-out group, to measure purchases the ads caused.
**Precisely:** Module 10 explains how to run one. [I]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="conversion-location"></a>
### Conversion location
**In plain words:** The place where the person is meant to take the action.
**Precisely:** The setting that says where the action happens, for example a website, an app, a messaging app, a phone call or an instant form `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [00-foundations](00-foundations.md), [08-leads-messaging](08-leads-messaging.md), [09-app](09-app.md)

<a id="conversion-rate"></a>
### Conversion rate
**In plain words:** The share of people who clicked who then did the thing you wanted.
**Precisely:** Results ÷ link clicks, as used in [11-diagnostics](11-diagnostics.md). Because results follow the attribution setting, the numerator can include purchases by people who saw or engaged with the ad without clicking, so it is not a pure after-click rate; for that, use 7-day click results ÷ link clicks. Ads Manager shows it under the funnel columns "Results rate per link clicks" and "Purchases rate per link clicks" in the Advanced tab; the word "conversion rate" alone has no single Meta definition, so always say what the denominator is (clicks, landing page views or visits) `[M]` `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="conversions-api"></a>
### Conversions API
**In plain words:** A way for your own server, platform or CRM to send events to Meta directly.
**Precisely:** An interface that connects marketing data (website, app, business messaging and offline conversions) from the advertiser's server, website platform, app or CRM (customer relationship management) system to Meta systems used to optimise targeting, lower cost per result and measure outcomes `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="conversions-api-gateway"></a>
### Conversions API Gateway
**In plain words:** One of the two Gateway Products; an instance can be upgraded from it to the Signals Gateway.
**Precisely:** [M]
**Home:** [02-signals-update](02-signals-update.md)

<a id="conversion-value"></a>
### Conversion value
**In plain words:** The one small number the app writes into Apple's system to summarise what that person did after installing, for example "reached level 5" or "bought something".
**Precisely:** In SKAdNetwork 4 (the fourth version of Apple's system) the fine conversion value is a 6-bit integer from 0 to 63 that the advertiser maps to events, plus a coarse value with three states (low, medium, high) `[P]`. This is different from the monetary "conversion value" metric in Ads Manager, which is the sum of the `value` sent with events `[M]`; the two are never the same thing.
**Home:** [09-app](09-app.md)

<a id="cookie"></a>
### Cookie
**In plain words:** A small text file a website stores in the visitor's browser so that it can recognise the browser later.
**Precisely:** A name and value stored by a site in the browser; the Pixel uses cookies named `_fbp` and `_fbc` `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="copied-ad"></a>
### Copied ad
**In plain words:** Read here as an ad reproduced from an existing ad or post.
**Precisely:** The report that uses the phrase does not define it, and no platform page found does either. [I]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="core-setup"></a>
### Core setup
**In plain words:** The mildest restriction on a data source, which strips detail from what is sent.
**Precisely:** A set of restrictions, applied by the advertiser or by Meta, that limits custom parameters and cuts any URL to its domain `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="cost-control"></a>
### Cost control
**In plain words:** Any setting that limits how much you pay per result instead of leaving the price entirely to the system.
**Precisely:** Cost control is the umbrella Meta's pages use for the strategies in which you enter an amount: cost per result goal, ROAS goal and bid cap `[M]`. (Highest volume and highest value need no amount.)
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="cost-per-conversion-lift"></a>
### Cost per conversion lift
**In plain words:** The cost of each conversion the ads added, which Meta's field list calls cost per incremental conversion; an estimate, because it divides spend by an estimated number of incremental conversions.
**Precisely:** `[M]`
**Home:** [10-measurement-update](10-measurement-update.md)

<a id="cost-per-incremental-purchase"></a>
### Cost per incremental purchase
**In plain words:** Spend divided by purchases the ads caused, as measured by a lift study.
**Precisely:** [P]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="cost-per-lead"></a>
### Cost per lead
**In plain words:** What you paid for each lead.
**Precisely:** Amount spent ÷ leads, the cost per result when the result is a lead `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="cost-per-result"></a>
### Cost per result
**In plain words:** The amount spent divided by the number of results.
**Precisely:** Cost per result is amount spent ÷ results `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="cost-per-result-goal"></a>
### Cost per result goal
**In plain words:** The cost per result is what one result costs you on average, and the goal is the average you want.
**Precisely:** Cost per result is amount spent ÷ results under the ad set's attribution setting `[M]`; a cost per result goal tells the system to get as many results as possible while keeping the average cost per result around the amount entered, and Meta does not guarantee that the average will be met `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="country-feed"></a>
### Country feed
**In plain words:** An extra feed that overrides certain main-feed fields, such as price, title and description, for viewers in one country.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

<a id="cpc"></a>
### CPC
**In plain words:** What each click cost.
**Precisely:** Amount spent ÷ clicks, in the same two versions `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="cpm"></a>
### CPM
**In plain words:** What you pay for every thousand showings of an ad.
**Precisely:** Amount spent ÷ impressions × 1,000 `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="creative"></a>
### Creative
**In plain words:** Everything a person sees of your ad: the picture or video, the words and the button.
**Precisely:** The media (images or video), the text (primary text, headline, description), the call-to-action (CTA) button and, where relevant, the destination that together make up one ad `[I]`. Meta's Ads Manager groups these under "Ad creative" `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="creative-diversity"></a>
### Creative diversity (column)
**In plain words:** A report on how alike the ads in an ad set look.
**Precisely:** A column seen in the Ads Manager column picker on 30 November 2026, marked as in development; no Meta page documents how it is computed `(UI)` `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="creative-fatigue"></a>
### Creative fatigue
**In plain words:** An ad wearing out because the same people have seen it too often.
**Precisely:** Meta's Delivery column shows "Creative limited" when cost per result is above that of past ads but less than twice as much, and "Creative fatigue" when it is twice as much or more `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="creative-testing-feature"></a>
### Creative testing feature
**In plain words:** A tool inside an existing campaign that splits delivery between a small set of test ads.
**Precisely:** A separate product from the A/B test tool whose setup, variant count, budget and winner rule are described, in the material read for this knowledge base, only by practitioners and Meta's AI assistant; no Meta page on it was read `[P]`.
**Home:** [06-creative](06-creative.md)

<a id="creator"></a>
### Creator
**In plain words:** The person or publisher who makes and posts the content.
**Precisely:** Meta's pages describe the posting account as a Facebook Page, group or profile, or an Instagram account with access to the branded content tool. [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="creator-marketplace"></a>
### Creator marketplace
**In plain words:** A directory where brands find creators; brands join in Meta Business Suite and creators from their professional dashboard in the Instagram app.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="crm"></a>
### CRM
**In plain words:** The software where a business keeps its contacts and tracks what happens to each.
**Precisely:** A database such as Salesforce, HubSpot or Zoho that holds each lead's record and status; in Meta's lead flow it is the system that sends the later outcomes back `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="ctr"></a>
### CTR
**In plain words:** The share of showings that produced a click.
**Precisely:** Clicks ÷ impressions, in a "(all)" version and a link-click version `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="custom-audience"></a>
### Custom audience
**In plain words:** A group made from people you already know about.
**Precisely:** An audience built from your own sources: a customer list, website activity (via the Pixel), app activity, offline activity, catalogue activity, or engagement on Meta (video, lead forms, Instagram, Page, events and so on) `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="custom-breakdown"></a>
### Custom breakdown
**In plain words:** Your own grouping of accounts, campaigns, ad sets and ads, using your own filters, such as a product line or a naming convention; it can be private or shared with the business.
**Precisely:** [M]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="custom-conversion"></a>
### Custom conversion
**In plain words:** A rule you create inside Events Manager that counts something more specific, such as visits to a thank-you page.
**Precisely:** A rule applied to standard events, custom events or all URL traffic, created in Events Manager; it can be used as a performance goal or to define audiences `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="customer-list"></a>
### Customer list
**In plain words:** An audience made by uploading a file of customers' contact details, which Meta scrambles before matching.
**Precisely:** Customer list is a custom audience built by uploading a file of contact details such as emails and phone numbers, which Meta hashes (turns into an irreversible code) before matching them to accounts `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="custom-event"></a>
### Custom event
**In plain words:** An event you name yourself.
**Precisely:** An action sent with `fbq('trackCustom')`, with a name of up to 50 characters `[M]`.
**Home:** [02-signals](02-signals.md)

## D

<a id="daily-budget"></a>
### Daily budget
**In plain words:** Roughly what you are willing to spend per day.
**Precisely:** The daily budget is the approximate amount to spend per day, averaged over the calendar week (Sunday to Saturday); spend on one day may reach up to 75% above it, but the week will not exceed seven times the daily budget `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [00-foundations](00-foundations.md), [01-system-model](01-system-model.md)

<a id="data-pipeline"></a>
### Data pipeline
**In plain words:** The route one set of events takes inside the Signals Gateway: one or more data sources, optional filters, and one or more data destinations.
**Precisely:** [M]
**Home:** [02-signals-update](02-signals-update.md)

<a id="data-processing-options"></a>
### Data processing options
**In plain words:** The parameter that carries the Limited Data Use choice, whose only accepted value is `LDU`, optionally with a country field and a state field.
**Precisely:** `[M]`
**Home:** [13-policy-privacy-update](13-policy-privacy-update.md)

<a id="data-retention"></a>
### Data retention
**In plain words:** How far back the platform keeps data you can still query; ads metrics are available for reporting for a maximum of 37 months.
**Precisely:** [M]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="dataset"></a>
### Dataset
**In plain words:** The container in your Meta account that receives events.
**Precisely:** A container that can gather events from the Pixel, the App Events API, the legacy Offline Conversions API and the Messaging Events API; server events are linked to a dataset ID `[M]`.
**Home:** [02-signals](02-signals.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="dataset-quality-api"></a>
### Dataset Quality API
**In plain words:** A way to read, by program, the health scores of a dataset: how well events match people, how many arrive, how fresh they are.
**Precisely:** A Meta developer interface that returns, per dataset, event match quality (score out of 10, web events only), event coverage (7-day average share of Pixel events covered by Conversions API events sharing deduplication keys), deduplication-key feedback, data freshness, event delay and diagnostics; offline events use a separate offline version `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="data-source"></a>
### Data source
**In plain words:** Anything that reports such actions to Meta.
**Precisely:** It is an object that tracks actions people take on a website, mobile app or in a shop `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="data-source-category"></a>
### Data source category
**In plain words:** A label about what your website, app or shop is about, which can limit what data from it Meta will use.
**Precisely:** A category (for example health and wellness, or financial service) that Meta or the advertiser assigns to a data source, such as a Pixel, an app or an offline event set, based on the topics, products or services it offers `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="decomposition"></a>
### Decomposition
**In plain words:** Splitting one number into the parts that multiply to make it.
**Precisely:** Writing cost per result as CPM ÷ (1,000 × click-through rate × conversion rate), and return on ad spend as that chain with average order value added, so that each part can be compared between two periods `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="deduplication"></a>
### Deduplication
**In plain words:** Recognising that two messages describe one action and keeping only one.
**Precisely:** The process by which Meta discards a later copy when the event name and the event ID match and both arrive within 48 hours `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="deep-link"></a>
### Deep link
**In plain words:** A link that opens a particular screen inside your app instead of just opening the app.
**Precisely:** Meta describes it as sending people to specific content in the app so that the first in-app landing is relevant to the ad `[M]`.
**Home:** [09-app](09-app.md)

<a id="deferred-deep-link"></a>
### Deferred deep link
**In plain words:** A deep link for someone who has not installed the app yet: it remembers where they were going, sends them to the store, and after install and first open takes them to that screen.
**Precisely:** Deep links are for people who already have the app, deferred deep links for people who do not, and Meta uses them for install ads `[M]`.
**Home:** [09-app](09-app.md)

<a id="delivery-column"></a>
### Delivery column
**In plain words:** The label that says whether an item is running, waiting or blocked.
**Precisely:** The label in Ads Manager that says whether an item is running, waiting or blocked `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Same definition as:** [delivery status](#delivery-status)

<a id="delivery-report"></a>
### Delivery report
**In plain words:** A downloadable .csv file showing where ads appeared, with impressions per publisher.
**Precisely:** It lags by about 3 to 5 days. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="delivery-status"></a>
### Delivery status
**In plain words:** The label that says whether an item is running, waiting or blocked.
**Precisely:** The label in Ads Manager that says whether an item is running, waiting or blocked `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="destination"></a>
### Destination
**In plain words:** The place a person lands after tapping the ad.
**Precisely:** Where a person goes after the call to action: a website, an app, a phone call, a messaging app, an Instagram profile, a Facebook Page, an Instant Experience or a Facebook event; the options depend on the conversion location, ad format and creative `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="detailed-targeting"></a>
### Detailed targeting
**In plain words:** Choosing people by interests, behaviours and demographics Meta has inferred.
**Precisely:** The ad-set-level options (interests, behaviours, education, work, family status and similar segments) that describe people by attributes `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="diagnosis"></a>
### Diagnosis
**In plain words:** Working out why a result changed before deciding what to do about it.
**Precisely:** A fixed sequence of checks, ordered from the cheapest and most likely cause to the least, each of which removes a class of causes; the order is ours `[I]`, built from what Meta and practitioners document.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="digital-markets-act"></a>
### Digital Markets Act
**In plain words:** The EU law on very large platforms called gatekeepers, which here include Google, Meta and Amazon.
**Precisely:** It matters to advertisers because a Commission study looked at whether it opened up advertising data to them. [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="digital-services-act"></a>
### Digital Services Act
**In plain words:** The EU law on online platforms.
**Precisely:** In this period it covers public ad repositories (Article 39), rules for reporting illegal content, and a fine ceiling of 6% of total worldwide annual turnover. Facebook and Instagram are each reported as a "very large online platform" (at least 45 million monthly EU users). [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="dimension"></a>
### Dimension
**In plain words:** An attribute used to separate rows, such as day, age or country.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="disabled-account"></a>
### Disabled account
**In plain words:** An ad account Meta has switched off so that it cannot run ads.
**Precisely:** Failed payments can lead to this. [A]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="dma"></a>
### DMA
**In plain words:** An EU law that sets duties on very large platforms, including how they ask users to choose about personalised ads.
**Precisely:** The law under which the European Commission examined Meta's "pay or consent" model `[P]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="draft-mode"></a>
### Draft mode
**In plain words:** A setting that saves new campaign work for review before it is published.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="dynamic-creative"></a>
### Dynamic creative
**In plain words:** You upload several pictures, headlines and texts and Meta mixes them.
**Precisely:** An ad-level feature in which the advertiser provides several creative elements and Meta combines them into variations according to the elements and placements chosen `[M]`.
**Home:** [06-creative](06-creative.md)

## E

<a id="engagement"></a>
### Engagement
**In plain words:** The objective for getting people to interact with the ad or with a Meta destination.
**Precisely:** Its conversion location is usually "On your ad", with an engagement type such as Video views, Post engagement or Event responses. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="engagement-custom-audience"></a>
### Engagement custom audience
**In plain words:** An audience of people who interacted with your content on Meta's apps.
**Precisely:** Engagement custom audience is built from what people did on Meta's apps with your content.
**Home:** [05-audiences](05-audiences.md)

<a id="engage-through"></a>
### Engage-through attribution
**In plain words:** Counting conversions that follow a like, share, save or comment, or a played video, within one day.
**Precisely:** It counts conversions within 1 day after a like, share, save, comment or other non-link click, and for video ads also after a played video (at least 5 seconds, or 97% of a video shorter than 5 seconds). It is the new name, from March 2026, for what was called "engaged-view" `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="engage-through-attribution"></a>
### Engage-through attribution
**In plain words:** A rule that credits an ad after someone engaged with it; for video, by watching for a minimum time, reportedly cut from 10 seconds to 5 in March 2026.
**Precisely:** [I]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="enhancement"></a>
### Enhancement
**In plain words:** One switch inside Advantage+ creative, such as adding music or touching up an image.
**Precisely:** One of the individual features Meta lists (30 of them); some use generative AI, some do not, some are on by default, and any can be turned off `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="estimated-action-rate"></a>
### Estimated action rate
**In plain words:** This is Meta's guess of how likely this person is to do what the advertiser wants after seeing this ad.
**Precisely:** It is a machine-learning prediction of the probability that the person takes the action the ad set is optimised for `[M]`. That action is the optimisation event (in plain words, the thing you ask Meta to go and get, such as a purchase), and each time it is achieved it counts as a result (precisely, the number of times the ad set achieved the outcome it is optimised for, under its attribution setting) `[M]`.
**Home:** [01-system-model](01-system-model.md)

<a id="evaluation-window"></a>
### Evaluation window
**In plain words:** The stretch of days you look at before you judge.
**Precisely:** A period that starts after the last significant edit and is long enough to cover every weekday and the conversion delay of the attribution setting `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="event"></a>
### Event
**In plain words:** One recorded action, such as "viewed a product" or "bought something".
**Precisely:** A single action sent to Meta with a name (`event_name`), a time and optional extra detail; a purchase made once is one event `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="event-ad"></a>
### Event ad
**In plain words:** An ad that promotes a Facebook event, so people can respond to it or buy tickets, instead of promoting a product or a website.
**Precisely:** `[M]`
**Home:** [03-campaign-structure-update](03-campaign-structure-update.md)

<a id="event-coverage"></a>
### Event coverage
**In plain words:** How much of what the Pixel sees the server also sends.
**Precisely:** The ratio of Conversions API events to unique Pixel browser events for the same event; Meta's target is 75% `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="event-id"></a>
### Event ID
**In plain words:** A label that is the same on both copies of one action.
**Precisely:** A unique string chosen by the advertiser: `eventID` on the Pixel side and `event_id` on the server side `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="event-match-quality"></a>
### Event Match Quality
**In plain words:** A score for how well the contact details you send can be linked to a Meta account.
**Precisely:** A score out of 10 for each server event, calculated from the quality of the customer information sent and the percentage of event instances matched to Meta accounts, using the last 48 hours of data `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="event-response"></a>
### Event response
**In plain words:** A person marking Going or Interested on a Facebook event as a result of seeing your ad.
**Precisely:** Cost per event response is amount spent divided by event responses. [M, I]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="events-manager"></a>
### Events Manager
**In plain words:** Meta's tool where a business connects and checks the data it sends Meta about its site or app.
**Precisely:** The tool where the business connects and checks the data it sends Meta about what happens on its site or app `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="exclusion"></a>
### Exclusion
**In plain words:** A group you tell Meta never to show the ad to.
**Precisely:** An exclusion is a group you tell Meta never to show the ad to.
**Home:** [05-audiences](05-audiences.md)

<a id="existing-customer-budget-cap"></a>
### Existing-customer budget cap
**In plain words:** A setting that limited how much of a legacy shopping campaign's money could go to people who had already bought.
**Precisely:** The share (0 to 100) of the budget allowed on existing customers, a cap and not a floor; it is retired with the legacy type `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

## F

<a id="feed-verification"></a>
### Feed verification
**In plain words:** A way for a partner to see what content appeared next to an advertiser's ads, through Meta's brand safety and suitability APIs, so the advertiser can judge brand suitability.
**Precisely:** `[M]` `[I]`
**Home:** [13-policy-privacy-update](13-policy-privacy-update.md)

<a id="first-party-cookie"></a>
### First-party cookie
**In plain words:** A cookie set by the website the person is visiting, as opposed to one set by another company's site.
**Precisely:** The Pixel saves `_fbp` as a first-party cookie for the website's own domain, and `_fbc` is stored under the advertiser's domain `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="flexible-ad"></a>
### Flexible ad
**In plain words:** One ad that holds many assets and lets Meta choose the combination for each person.
**Precisely:** Meta's recommended replacement for dynamic creative in Sales and App promotion campaigns; one ad can hold up to ten images or videos `[M]`. Meta's own description page for it was not read for this knowledge base; the detail in this module comes from practitioners `[P]`.
**Home:** [06-creative](06-creative.md)

<a id="flexible-media"></a>
### Flexible media
**In plain words:** A switch that lets one image or video run on more placements than it was made for.
**Precisely:** An automated feature that delivers a single image or video asset to additional placements when it may improve performance; it is a different feature from the flexible ad `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="follow"></a>
### Follow
**In plain words:** A person choosing to see an account's future posts.
**Precisely:** The platform pages read do not define it and name no "follows" goal; the closest link is the Instagram goal "Visit your profile", described as best for gaining new followers. [I]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="format"></a>
### Format
**In plain words:** The shape of the ad: one image, one video, a swipeable row of cards, or a cover followed by products.
**Precisely:** The layout types Meta documents: single image, single video, carousel (2 to 10 cards on Facebook Feed), and collection (a cover image or video followed by product images that opens a full-screen Instant Experience) `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="foundation-model"></a>
### Foundation model
**In plain words:** That is a very large model trained on broad data that does not make the final decision itself but teaches the smaller models that do.
**Precisely:** In Meta's usage GEM "improves other ads recommendation models" and is not described as the model that serves each request `[E]`.
**Home:** [01-system-model](01-system-model.md)

<a id="frequency"></a>
### Frequency
**In plain words:** The average number of times each person saw the ads: impressions divided by reach.
**Precisely:** Impressions ÷ reach `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="frequency-cap"></a>
### Frequency cap
**In plain words:** A ceiling on how many times one person sees the ad in a period.
**Precisely:** It is the auction default, and reservation defaults to 2 impressions per 7 days on one help page. [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="funding-source"></a>
### Funding source
**In plain words:** Where the money for ads comes from.
**Precisely:** It can be a payment method charged after you spend, a balance you load first, or a credit arrangement billed later. [I]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="funnel"></a>
### Funnel
**In plain words:** The usual path from a stranger noticing a business to a customer buying, drawn as a funnel because each step has fewer people than the one before.
**Precisely:** It is a way of thinking, not a Meta setting `[I]`.
**Home:** [00-foundations](00-foundations.md)

<a id="funnel-stage"></a>
### Funnel stage
**In plain words:** A step a lead passes through on the way to becoming a customer.
**Precisely:** A status value in the CRM (for example "contacted", "meeting booked", "contract signed") that is sent to Meta as an event `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

## G

<a id="gdpr"></a>
### GDPR
**In plain words:** The EU's main privacy law.
**Precisely:** The regulation under which several European courts have judged Meta's tracking `[P]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="generative-ai"></a>
### Generative AI (in creative)
**In plain words:** Software that produces new pictures, video or words rather than only resizing what you gave it.
**Precisely:** In Meta's creative tools it covers text generation, text improvements, background generation, image expansion and similar features, governed by supplemental Ad Creative Generative AI Terms `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="geo-test"></a>
### Geo test
**In plain words:** A test that changes advertising in some regions and compares them with regions where nothing changed.
**Precisely:** An experiment that changes advertising in some geographic areas and compares them with areas where nothing changed; GeoLift is Meta's open-source tool for this, based on synthetic-control methods `[P]`.
**Home:** [10-measurement](10-measurement.md)

<a id="gross-margin"></a>
### Gross margin
**In plain words:** The share of the price left after paying the direct cost of the product.
**Precisely:** The share of the price left after the direct cost of the product.
**Home:** [00-foundations](00-foundations.md)

<a id="gtin"></a>
### GTIN
**In plain words:** It is the barcode number.
**Precisely:** A Global Trade Item Number, given as digits only (UPC 12 digits, EAN 13, JAN 8 or 13, ISBN-13 or ITF-14); an `mpn` (manufacturer part number) is the alternative `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

## H

<a id="hashing"></a>
### Hashing
**In plain words:** Scrambling a piece of text, such as an email address, with a fixed recipe so the original cannot be read but identical inputs always give identical scrambles.
**Precisely:** Meta does not accept unhashed contact information (names, email, phone) except for fields listed as "do not hash", and the hash used is SHA-256 `[M]`.
**Home:** [02-signals](02-signals.md) · **Also in:** [13-policy-privacy](13-policy-privacy.md)

<a id="highest-value"></a>
### Highest value
**In plain words:** "get me the most purchase value for this budget".
**Precisely:** Highest value spends the budget while bidding for the highest possible purchase values and needs conversion values to be sent `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="highest-volume"></a>
### Highest volume
**In plain words:** "get me as many results as possible for this budget".
**Precisely:** Highest volume spends the full budget and does not control the cost per result, which can rise or fall with competition; it is the default when no cost control is entered `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="holdout"></a>
### Holdout
**In plain words:** The part of the audience, or regions, deliberately kept from seeing the ads to serve as a comparison.
**Precisely:** The part of the audience, or the set of regions, deliberately kept from seeing the ads so that it can serve as the comparison `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="hold-rate"></a>
### Hold rate
**In plain words:** Of those who got past the opening, the share who stayed.
**Precisely:** A practitioner ratio, not a Meta metric: video plays that reached the 50% point ÷ 3-second video plays (the formula one vendor states); other formulas are in use `[P]`.
**Home:** [06-creative](06-creative.md)

<a id="hook-rate"></a>
### Hook rate
**In plain words:** The share of people who watched past the opening.
**Precisely:** A practitioner ratio, not a Meta metric: 3-second video plays ÷ impressions (the formula one vendor states) `[P]`.
**Home:** [06-creative](06-creative.md)

## I

<a id="impression"></a>
### Impression
**In plain words:** An impression is one showing of an ad.
**Precisely:** It is counted each time an ad first appears on a screen, with invalid (non-human) traffic excluded `[M]`.
**Home:** [01-system-model](01-system-model.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="impressions"></a>
### Impressions
**In plain words:** How many times the ad was shown, so one person seeing it three times adds 1 to reach and 3 to impressions.
**Precisely:** [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="incremental-attribution"></a>
### Incremental attribution
**In plain words:** A way of crediting conversions that uses predictions of whether the ad actually caused them.
**Precisely:** An attribution model that uses machine-learning predictions of whether the ad caused the conversion to decide how much credit conversions get, and optimises delivery on that basis `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [04-bidding-budget](04-bidding-budget.md)

<a id="incrementality"></a>
### Incrementality
**In plain words:** How much extra happened because of the ads.
**Precisely:** The conversions that would not have happened without the ads; an incremental conversion is one caused by the ad `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="incrementality-factor"></a>
### Incrementality factor (IF)
**In plain words:** The ratio of measured extra sales to the sales the platform reports; above 1 means the platform understates the effect.
**Precisely:** The ratio of measured incremental sales to the sales a platform reports. An IF above 1.0 means the platform's number understates the ads' effect, below 1.0 that it overstates it `[P]`.
**Home:** [10-measurement](10-measurement.md)

<a id="incremental-roas"></a>
### Incremental ROAS
**In plain words:** Revenue the ads caused divided by spend.
**Precisely:** [P]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="in-process-ad-object"></a>
### In-process ad object
**In plain words:** A campaign, ad set, ad or creative whose request has been received and which is still in the background post-processing phase (`effective_status` value `IN_PROCESS`).
**Precisely:** `[M]`
**Home:** [11-diagnostics-update](11-diagnostics-update.md)

<a id="insights-api"></a>
### Insights API
**In plain words:** The interface through which a program asks for reporting numbers, the same numbers Ads Manager shows.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="instagram-account"></a>
### Instagram account
**In plain words:** Its profile on Instagram.
**Precisely:** The Page and the Instagram account are the identity an ad is shown as, and an ad account needs permission to use them `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="instant-experience"></a>
### Instant Experience
**In plain words:** A full-screen experience that opens when someone taps an ad.
**Precisely:** Meta reports view time and view percentage for it. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="instant-form"></a>
### Instant form
**In plain words:** A form that opens inside Facebook or Instagram, often with the person's details already filled in.
**Precisely:** A conversion location that lets people submit a form without leaving the app; Meta designs it to generate and qualify leads `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md) · **Also in:** [03-campaign-structure](03-campaign-structure.md)

<a id="in-stream"></a>
### In-stream
**In plain words:** An ad that plays inside someone else's video, as opposed to sitting between posts.
**Precisely:** [M, I]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="inventory-filter"></a>
### Inventory filter
**In plain words:** The control that sets how sensitive the surrounding content may be, at Expanded, Moderate or Limited.
**Precisely:** It does not block publishers. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="invoice"></a>
### Invoice
**In plain words:** The monthly bill issued under a line of credit, due within 30 calendar days of its issue date.
**Precisely:** [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="ios-14-campaign"></a>
### iOS 14+ campaign
**In plain words:** An app promotion campaign that targets people using iOS 14 or later.
**Precisely:** An iOS 14+ campaign is an app promotion campaign that targets people on iOS 14 or later.
**Home:** [09-app](09-app.md)

<a id="item-id"></a>
### Item**, **SKU** and **item ID
**In plain words:** An item is one sellable product; its ID is the code that identifies it.
**Precisely:** Each row of a product catalog is one product, meaning one unique size or colour variant, and the `id` field is a unique code, preferably the stock-keeping unit (SKU, the seller's own code for one exact product); it is case-sensitive, at most 100 characters, used once, and must differ from any group ID `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

## J

*No terms in this glossary start with J.*

## K

*No terms in this glossary start with K.*

<a id="knowledge-source"></a>
### Knowledge source
**In plain words:** Information given to the agent to answer from instead of the model's general knowledge: business info, FAQs, files and websites.
**Precisely:** [I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

## L

<a id="landing-page-view"></a>
### Landing page view
**In plain words:** A click after which the destination page or app actually finished loading.
**Precisely:** Landing page view is a click after which the destination page or app actually loaded `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="language-feed"></a>
### Language feed
**In plain words:** An extra feed that overrides certain main-feed fields for viewers who use one language.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

<a id="lead"></a>
### Lead
**In plain words:** A person who has shown interest and given you a way to contact them.
**Precisely:** In Meta's lead products it is a record created when a person submits a form, starts a qualifying messaging conversation, or places a call, carrying the contact details or answers they gave `[M]`. (The definition is ours, built from how Meta's pages use the word; Meta's pages do not define it in one sentence `[I]`.)
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="leadgen-webhook"></a>
### Leadgen webhook
**In plain words:** A message Meta's servers send to your server the moment someone submits a lead form, so you need not keep asking whether anything new arrived.
**Precisely:** It is a notification for the `leadgen` field of a Page subscription, and the `leadgen_id` it carries is used to fetch the lead's data. `[M]`
**Home:** [08-leads-messaging-update](08-leads-messaging-update.md)

<a id="lead-id"></a>
### Lead ID
**In plain words:** The number Meta stamps on each lead so the same lead can be recognised later.
**Precisely:** The Meta lead ID (called `leadgen_id` in the developer pages), a 15 to 17 digit identifier; it is the most reliable key for matching a CRM outcome to the ad that produced the lead `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="lead-quality"></a>
### Lead quality
**In plain words:** How likely a lead is to become a customer.
**Precisely:** Meta has no single definition; "quality" is whatever the business decides counts, and Meta's own quality results state that the business defined it `[M]`.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="lead-retrieval"></a>
### Lead retrieval
**In plain words:** Getting the answers a person gave, through a Graph API read of a lead (or of all leads for a form) using the `leadgen_id`. It needs the `leads_retrieval` permission.
**Precisely:** `[M]`
**Home:** [08-leads-messaging-update](08-leads-messaging-update.md)

<a id="learning-limited"></a>
### Learning limited
**In plain words:** An ad set that is unlikely to get enough results after its last significant edit; this is not a penalty.
**Precisely:** An ad set is "Learning limited" when it is unlikely to get about 50 optimisation events in the week after its last significant edit `[M]`. It is not a penalty: it means the budget is not being spent effectively because the delivery system cannot optimise with the current setup.
**Home:** [01-system-model](01-system-model.md)

<a id="learning-phase"></a>
### Learning phase
**In plain words:** It is the early period when the system is still working out how to deliver the ad set well, and results are less steady.
**Precisely:** It starts when you create an ad set or make a significant edit (a change big enough that Meta restarts the phase), and the ad set usually leaves it after about 50 results in the week after the last significant edit `[M]`.
**Home:** [01-system-model](01-system-model.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="legacy-campaign-types"></a>
### Legacy campaign types
**In plain words:** The older automatic campaign types that Meta has retired.
**Precisely:** Advantage+ shopping campaigns (ASC, one ad set serving both new and existing customers) and Advantage+ app campaigns (AAC), which were the earlier versions of Advantage+ sales and Advantage+ app campaigns `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="less-personalised-ads"></a>
### Less-personalised ads
**In plain words:** An option for people in the EU, the European Economic Area (EEA) and Switzerland to see ads that use less of their data.
**Precisely:** Ads that use context from the current session plus age, location, gender and how the person engages with ads `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="lever"></a>
### Lever
**In plain words:** One of the three switches that decide whether a campaign counts as Advantage+.
**Precisely:** The budget, the audience and the placements; Meta's developer documents expose each as a read-only state flag `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="lifetime-budget"></a>
### Lifetime budget
**In plain words:** The total you are willing to spend over the whole run.
**Precisely:** A lifetime budget is the amount for the whole run of a campaign (with Advantage+ campaign budget) or an ad set, spread over the selected dates, with more spent on better days and less on weaker ones `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="lift"></a>
### Lift
**In plain words:** The percentage boost the ads gave.
**Precisely:** In Meta's Conversion Lift, incremental conversions divided by the estimated conversions that would have happened without ads, among the people reached `[M]`. The exact formula is.
**Home:** [10-measurement](10-measurement.md)

<a id="lift-percentage"></a>
### Lift percentage
**In plain words:** Incremental conversions divided by the estimated conversions without the ads, for example 900 ÷ 4,500 = 20%.
**Precisely:** `[M]` `[I]`
**Home:** [10-measurement-update](10-measurement-update.md)

<a id="lift-study"></a>
### Lift study
**In plain words:** A comparison of people who could see your ads with a similar group who could not, to measure what the ads caused.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="limited-data-use"></a>
### Limited Data Use
**In plain words:** A flag you send with events so Meta treats US residents of certain states under stricter data rules.
**Precisely:** A data-processing option, value `LDU`, which makes Meta process the event data as a service provider and limit its use under its State-Specific Terms `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [02-signals](02-signals.md)

<a id="line-of-credit"></a>
### Line of credit
**In plain words:** An arrangement that lets an eligible business spend first and pay later by monthly invoice; the credit limit is the most unpaid spend allowed at any time.
**Precisely:** [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="link-click"></a>
### Link click
**In plain words:** A tap that sends the person to where the ad points.
**Precisely:** A click on a link within the ad that led to a destination or experience, on or off Meta's apps `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="local-ads"></a>
### Local ads
**In plain words:** Ads that promote a physical business to people near it, targeting a radius around a location.
**Precisely:** `[M]`
**Home:** [05-audiences-update](05-audiences-update.md)

<a id="lookalike-audience"></a>
### Lookalike audience
**In plain words:** "more people like these people".
**Precisely:** An audience Meta builds by finding people who resemble a source audience, with a percentage that sets how close (small) or how wide (large) the resemblance is `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="lower-funnel"></a>
### Lower funnel
**In plain words:** Campaigns aimed at a conversion, such as a sale, a lead or an app action, rather than at awareness.
**Precisely:** Lower funnel means, in this knowledge base, campaigns optimised for a conversion: Sales, Leads and App promotion. This is our definition `[I]`: Meta names six objectives and does not label any of them as lower funnel, apart from stating that Awareness is not `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="lower-funnel-campaign"></a>
### Lower-funnel campaign
**In plain words:** A campaign aimed at a conversion: a sale, a lead or an app promotion.
**Precisely:** Lower-funnel campaign means a campaign optimised for a conversion, that is, Sales, Leads and App promotion `[I]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

## M

<a id="managed-partner-ads"></a>
### Managed Partner Ads
**In plain words:** A programme in which a marketplace runs ads on behalf of its sellers.
**Precisely:** `[I]`
**Home:** [00-foundations-update](00-foundations-update.md)

<a id="manual-placements"></a>
### Manual placements
**In plain words:** You pick the placements yourself and everything else is off.
**Precisely:** [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="marketing-mix-modelling"></a>
### Marketing mix modelling
**In plain words:** An estimate of how much each marketing input, such as ad spend by channel, contributed to a result such as sales, using historical totals over time rather than individual user tracking.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="marketing-mix-model"></a>
### Marketing mix model (MMM)
**In plain words:** A statistical model that explains total sales from total spend by channel over time.
**Precisely:** It works on aggregated time series, with no user-level data, to estimate each channel's efficiency; Meta's open-source MMM package is Robyn `[E]`. Two of its building blocks: adstock (the idea that an ad's effect carries over into later weeks) and saturation (the idea that each extra unit of spend adds less) `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="match-score"></a>
### Match score
**In plain words:** A score out of ten for a customer list, showing how many uploaded rows were matched to accounts.
**Precisely:** Match score is a number out of ten shown for customer lists: matched rows ÷ uploaded rows at the last successful upload `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="mcp"></a>
### MCP
**In plain words:** (Model Context Protocol): a shared standard that lets an AI program talk to an outside service in a fixed way.
**Precisely:** [I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="mcp-client"></a>
### MCP client
**In plain words:** The AI program you use, for example Claude Code, ChatGPT, Cursor or Codex.
**Precisely:** It counts as supported on a Meta server only if that server's page lists it. [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="mcp-server"></a>
### MCP server
**In plain words:** The service that exposes tools to the client.
**Precisely:** Meta hosts the ads MCP server at https://mcp.facebook.com/ads. [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md) · **Also in:** [00-foundations-update](00-foundations-update.md)

<a id="median"></a>
### Median
**In plain words:** The middle result when all results are lined up, so half the studies did worse.
**Precisely:** [I]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="mer"></a>
### MER (marketing efficiency ratio)
**In plain words:** Total revenue divided by total marketing spend, whichever channel got the credit.
**Precisely:** The term is used by practitioners; no Meta page defines it `[P]`. A synonym in some tools is blended ROAS.
**Home:** [10-measurement](10-measurement.md)

<a id="meta-account"></a>
### Meta Account
**In plain words:** The planned replacement for Accounts Center, rolling out over about a year, which holds linked profiles and devices under one login with shared two-factor authentication.
**Precisely:** [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="meta-business-agent"></a>
### Meta Business Agent
**In plain words:** An automated assistant attached to a WhatsApp Business phone number that answers customers from the business's own information and calls the business's systems through connector tools.
**Precisely:** `[M]` `[I]`
**Home:** [00-foundations-update](00-foundations-update.md)

<a id="meta-business-agent-on-ads"></a>
### Meta Business Agent on ads
**In plain words:** A feature that lets Meta's agent chat with people who respond to an ad; it may not be available to every advertiser.
**Precisely:** `[M]`
**Home:** [03-campaign-structure-update](03-campaign-structure-update.md)

<a id="pixel"></a>
### Meta pixel
**In plain words:** A small piece of code on the website that tells Meta what visitors do.
**Precisely:** It is one of the tools that connect website event data to Meta, alongside the Conversions API (a way for the business's own server to send the same events directly to Meta) `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="meta-pixel"></a>
### Meta Pixel
**In plain words:** A piece of code on your website that reports visitor actions.
**Precisely:** JavaScript base code that runs in the visitor's browser and sends events (and automatic page information) to Meta `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="meta-set-daily-spending-limit"></a>
### Meta-set daily spending limit
**In plain words:** The most an ad account may spend each day; Meta sets it, and ads pause when it is reached.
**Precisely:** The most an ad account may spend per day, set by Meta (not the advertiser), starting low and rising with history; ads pause when it is reached and resume the next day `[M]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="metric"></a>
### Metric
**In plain words:** A number the system measures, such as amount spent or impressions.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="mini-app"></a>
### Mini app
**In plain words:** A small app that runs inside a bigger app, such as a messaging or super-app, where a shop can sell without owning the page.
**Precisely:** An app hosted inside a host app (for example Zalo Mini Apps), which can open web pages in a webview and share deep links; no Meta page read documents it as a conversion location `[M]` `[P]`.
**Home:** [02-signals](02-signals.md)

<a id="minimum-spend-target"></a>
### Minimum spend target
**In plain words:** A floor or ceiling on what one ad set may take from a campaign budget.
**Precisely:** With Advantage+ campaign budget an ad set can carry a minimum spend target (best effort, not a guarantee) and a maximum spend cap `[M]`. These are separate from the account spending limit and from Meta's own daily spending limit, which pause ads when reached `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="min-roas"></a>
### Min ROAS
**In plain words:** The older name of the ROAS goal, a floor for return on ad spend (purchase value divided by spend) that the system tries to keep on average.
**Precisely:** `[M]`
**Home:** [04-bidding-budget-update](04-bidding-budget-update.md)

<a id="mix-shift"></a>
### Mix shift
**In plain words:** The average changes because the blend changed, not because any part got better or worse.
**Precisely:** A change in a blended figure (CPM, CTR) caused by spend moving between placements, audiences or ads whose own figures stayed put; it is the arithmetic behind the breakdown effect `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="mobile-measurement-partner"></a>
### Mobile measurement partner
**In plain words:** An independent company whose software sits in your app and counts installs and in-app actions across all the networks you advertise on, not only Meta.
**Precisely:** Meta recommends measuring with a Meta Business Partner of this kind, because it works from click- and impression-level data with timestamps `[M]`; Meta's pages say an MMP can be used instead of, or alongside, Meta's own SDK to send app events `[M]`.
**Home:** [09-app](09-app.md)

<a id="modelled-conversion"></a>
### Modelled conversion
**In plain words:** A conversion Meta could not see directly and estimates instead.
**Precisely:** Meta says modelled (estimated) metrics come from statistical modelling of activity that is hard to count, used where event data is missing or incomplete; they do not include conversions Meta can count directly `[M]`.
**Home:** [10-measurement](10-measurement.md) · **Also in:** [02-signals](02-signals.md)

<a id="multidestination-ad"></a>
### Multidestination ad
**In plain words:** One ad that can send the person who clicks to more than one place; Meta uses the word for profile visit ads (Instagram profile or Facebook Page) and for messaging ads (Messenger, WhatsApp or Instagram Direct).
**Precisely:** `[M]`
**Home:** [04-bidding-budget-update](04-bidding-budget-update.md)

<a id="muse"></a>
### Muse
**In plain words:** Meta's AI assistant and agent app: software that does tasks such as planning a shop or buying, not only answering questions.
**Precisely:** Launched in the United States on 8 September 2026, for users aged 18 and over. [P]
**Home:** [27-recent-changes](27-recent-changes.md)

## N

<a id="noise"></a>
### Noise
**In plain words:** The day-to-day wobble that happens by chance even when nothing changed.
**Precisely:** Random variation in a count of results; the fewer the results, the larger the swing as a share of the total `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

## O

<a id="objective"></a>
### Objective
**In plain words:** The overall result you want from the campaign.
**Precisely:** Ads Manager offers six simplified objectives: Awareness, Traffic, Engagement, Leads, App promotion and Sales `[M]`. Meta does not call any of them "lower funnel"; in this knowledge base a lower-funnel campaign means a campaign optimised for a conversion, that is, Sales, Leads and App promotion `[I]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="odax"></a>
### ODAX
**In plain words:** The current set of six campaign objectives, short for Outcome-Driven Ad Experiences: Awareness, Traffic, Engagement, Leads, App promotion and Sales.
**Precisely:** [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="offer-merchandising"></a>
### Offer merchandising
**In plain words:** A settings area in Commerce Manager that controls which offers Meta may display automatically in ads leading to a shop or product browsing.
**Precisely:** [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="offers-integration"></a>
### Offers integration
**In plain words:** The way a platform partner sends sellers' discounts to Meta so they show on Meta's shopping surfaces and flow correctly through orders.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

<a id="omnichannel-ads"></a>
### Omnichannel ads
**In plain words:** One sales campaign that tries to win both website and in-store purchases.
**Precisely:** A sales optimisation that uses web events from the Pixel and in-store events sent through the Conversions API `[M]`. Shops ads are ads that let people browse products and build a cart on Facebook or Instagram, with checkout on the advertiser's own website `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="on-device-measurement"></a>
### On-device measurement
**In plain words:** Matching an ad view to a later purchase on the customer's own phone or computer.
**Precisely:** The Pixel setting "Measure conversions on customer devices" in Events Manager `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="optimisation-event"></a>
### Optimisation event
**In plain words:** The specific action that counts as a win, such as a purchase.
**Precisely:** The event the ad set is optimised for; its predicted probability is the [estimated action rate](14-glossary.md#estimated-action-rate) `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="optimisation-window"></a>
### Optimisation window
**In plain words:** The number of days after a person acts (for example installs the app) over which their purchase value is counted for optimisation.
**Precisely:** [I]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="organisation-confirmation"></a>
### Organisation confirmation
**In plain words:** The confirmation step for issue or political ad disclaimers, using documents with the organisation's legal name, address and EIN when automatic confirmation fails.
**Precisely:** [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="otp"></a>
### OTP
**In plain words:** (one-time passcode): a short code sent to the customer and typed back to prove who they are before the agent acts for them.
**Precisely:** Phone number match alone is not verification. [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="outbound-click"></a>
### Outbound click
**In plain words:** A click that takes the person out of Meta's apps.
**Precisely:** Outbound click is a click that takes the person out of Meta's apps `[M]`.
**Home:** [00-foundations](00-foundations.md)

## P

<a id="pacing"></a>
### Pacing
**In plain words:** Deciding when to spend and how hard to bid.
**Precisely:** Pacing turns budget and goals into a bid for each impression and adjusts it continually; it has a budget aspect (spread spend over the schedule) and a bid aspect (adjust the bid auction by auction), which Meta says work as one process `[M]`. Accelerated delivery (API `no_pacing`) removes the pacing adjustment from the bid `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="page"></a>
### Page
**In plain words:** The business's public profile on Facebook.
**Precisely:** The Page and the Instagram account are the identity an ad is shown as, and an ad account needs permission to use them `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="page-like"></a>
### Page like
**In plain words:** A person liking a Facebook Page.
**Precisely:** It is the result when the goal is Maximise number of Page likes, set under Engagement with the Facebook Page location. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="paid-partnership-label"></a>
### Paid partnership label
**In plain words:** The disclosure line above the post, worded "Paid partnership with" and the partner's name; a boosted post also shows an Ad label.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="parameter"></a>
### Parameter
**In plain words:** A detail attached to an event, such as how much the purchase was worth.
**Precisely:** A named field inside the event, for example `value`, `currency` or `content_ids`; the ones Meta defines are the standard parameters, and advertisers may add their own custom properties `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="parameter-builder"></a>
### Parameter Builder
**In plain words:** An open-source library (client-side JavaScript; server-side PHP, Java, Python, Node.js and Ruby) that builds `fbc`, `fbp` and the client IP address and normalises and hashes customer information.
**Precisely:** [M]
**Home:** [02-signals-update](02-signals-update.md)

<a id="partner-attribution"></a>
### Partner attribution
**In plain words:** Telling Meta that an API call was made for a client by a given partner, using the `x-meta-partner-id` header; it changes no permissions.
**Precisely:** [M][I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="partner-publisher"></a>
### Partner publisher
**In plain words:** A publisher that signed up for monetisation and follows Meta's Partner Monetisation Policies.
**Precisely:** Ads can still appear next to non-partners in some cases. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="partnership-ad"></a>
### Partnership ad
**In plain words:** An ad that runs from a creator's or partner's account instead of, or beside, the brand's.
**Precisely:** Formerly "branded content ads": a creator's or partner's handle runs the ad, the partner, the advertiser or both appear in the header, and the ad uses signals from both accounts `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="partnership-ads-hub"></a>
### Partnership Ads Hub
**In plain words:** A Meta tool where, per a page dated 27 July 2026, you request permission to run a creator's organic post as a partnership ad.
**Precisely:** Whether it is the same screen as Creator Marketing Hub is not stated. [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="passback"></a>
### Passback
**In plain words:** The route by which an independent verification company sends its brand safety and suitability measurements back to Meta through an API, so they can be reported to the advertiser.
**Precisely:** [A]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="payment-method"></a>
### Payment method
**In plain words:** The card, bank account, PayPal login or similar thing attached to an ad account so Meta can take money.
**Precisely:** Only an admin of the ad account can manage it. [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="payment-threshold"></a>
### Payment threshold
**In plain words:** The amount Meta lets build up before it charges you.
**Precisely:** The amount Meta lets accrue before it charges you `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="pay-or-consent"></a>
### Pay or consent
**In plain words:** A model where a platform asks people either to agree to personal data use for advertising or to pay for an ad-free version.
**Precisely:** [I]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="performance-goal"></a>
### Performance goal
**In plain words:** The thing the system is told to go and get.
**Precisely:** The outcome the delivery system bids on in the auction; it can differ from the objective (a Sales campaign can optimise for link clicks) `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [00-foundations](00-foundations.md), [08-leads-messaging](08-leads-messaging.md), [09-app](09-app.md)

<a id="personalised-destination"></a>
### Personalised destination
**In plain words:** A setting that chooses where a person lands after clicking the ad's call to action, instead of one fixed address.
**Precisely:** `[M]`
**Home:** [03-campaign-structure-update](03-campaign-structure-update.md)

<a id="placement"></a>
### Placement
**In plain words:** A particular spot where an ad can appear, such as Facebook Feed or Instagram Stories.
**Precisely:** A position within a platform (Facebook, Instagram, Messenger, WhatsApp, Threads, Meta Audience Network), and which ones are available depends on the objective and ad type `[M]`. Advantage+ placements means ads can run in all available placements and the system picks the most efficient opportunity for each impression `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="placement-asset-customisation"></a>
### Placement asset customisation
**In plain words:** Giving each placement its own version of the media.
**Precisely:** A feature in which the advertiser supplies different edits (for example a 9:16 video for Stories and Reels and a 4:5 or 1:1 one for Feed) and rules for where each is used `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="postback"></a>
### Postback
**In plain words:** The small message Apple sends to the ad network some time after an install to say "an ad of yours led to this install, and here is a coarse note about what the person did next".
**Precisely:** It is the report SKAdNetwork delivers; its contents depend on how many people were in the same bucket (Apple's "crowd anonymity" rule, which hides details when too few people share the same bucket) `[P]`. Meta's pages read for this module do not define it.
**Home:** [09-app](09-app.md)

<a id="post-engagement"></a>
### Post engagement
**In plain words:** The performance goal that tries to get people to interact with the ad post itself rather than leave for a destination.
**Precisely:** The platform pages read do not list which interactions count. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="post-level-permission"></a>
### Post-level permission
**In plain words:** The creator says yes to one post; it applies only to organic branded content posts.
**Precisely:** [M]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="predicted-lifetime-value"></a>
### Predicted lifetime value (pLTV)
**In plain words:** Your own forecast of how much a customer will be worth over time, sent to Meta with the event.
**Precisely:** A value sent as `predicted_ltv` in `custom_data` (or later as a delayed value event within 7 days) for pLTV optimisation, which needs a web Conversions API integration, one conversion event per dataset, a validated model, at least 5 distinct positive values with maximum at least 3 times the minimum, and at least 100 attributed conversions a week for 4 weeks `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [02-signals](02-signals.md)

<a id="prediction"></a>
### Prediction
**In plain words:** The forecast shown before you book, giving reach, frequency distribution, spend per day and placement distribution.
**Precisely:** A reservation is made by reserving a prediction. [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="prefill"></a>
### Prefill
**In plain words:** Whether a website audience is filled at creation with matching earlier activity.
**Precisely:** Prefill is, for website audiences, whether the audience is filled at creation with matching activity from before it existed (default on, up to 180 days) `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="preliminary-findings"></a>
### Preliminary findings
**In plain words:** A regulator's first view that a rule was broken; a fine follows only if the findings are confirmed.
**Precisely:** [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="prepaid-balance"></a>
### Prepaid balance
**In plain words:** Money you load into the account before spending (also called available funds).
**Precisely:** There is no payment threshold, and ads pause when the money runs out. [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="product-feed"></a>
### Product feed
**In plain words:** It is the file or link that carries your product list to Meta.
**Precisely:** It is a data file or URL (CSV, TSV, XML or Google Sheets) from which Commerce Manager reads items, either once or on a schedule `[M]`. A catalog can also be filled by a partner-platform sync, the Batch API or Meta's website crawler.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="product-set"></a>
### Product set
**In plain words:** It is a named subset of the catalog, such as "shoes under 100".
**Precisely:** A group of catalog products used to choose which products an ad promotes and which collections appear in a Shop `[M]`. Every catalog has an uneditable default set, "All products".
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="product-variant"></a>
### Product variant
**In plain words:** A variant is one version of a product (a size or colour); the group is the product they all belong to.
**Precisely:** Variants share an identical `item_group_id` (often the parent SKU) but each has its own `id` and differs by at least one variant attribute such as colour or size `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)
**See also:** [Variant](#variant) (the creative sense)

<a id="profile-visit"></a>
### Profile visit
**In plain words:** A person landing on your Instagram profile or Facebook Page after tapping the ad.
**Precisely:** It is the result when the goal is Profile visits, set under Traffic. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="profile-visit-ad"></a>
### Profile visit ad
**In plain words:** An ad whose goal is to bring people to an Instagram profile or a Facebook Page rather than to a website.
**Precisely:** `[M]`
**Home:** [04-bidding-budget-update](04-bidding-budget-update.md)

<a id="promotion"></a>
### Promotion** and **offer
**In plain words:** A discount attached to products or an ad.
**Precisely:** A promotion is an active discount shown on an eligible ad (possibly with the promo code auto-applied); an offer is one created in Commerce Manager, Ads Manager or an offer feed `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="prompt-based-ad-creation"></a>
### Prompt-based ad creation
**In plain words:** Building ad content from a written instruction you give the system, rather than from assets you supply (Meta's help page calls it "Prompts and responses").
**Precisely:** `[M]`
**Home:** [06-creative-update](06-creative-update.md)

<a id="prompt-injection"></a>
### Prompt injection
**In plain words:** Hidden text in content an agent reads (an email, a page, a customer message) that tries to give it new instructions.
**Precisely:** [I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="prospecting"></a>
### Prospecting
**In plain words:** Advertising to people who have not yet bought from or engaged with you.
**Precisely:** Prospecting means advertising to people who have not yet bought from or engaged with you.
**Home:** [05-audiences](05-audiences.md) · **Also in:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="publisher-block-list"></a>
### Publisher block list
**In plain words:** A block list of publisher URLs that you write as a .csv or .txt file or build from a delivery report.
**Precisely:** A separate content block list comes only through a Meta Business Partner. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="publisher-list"></a>
### Publisher list
**In plain words:** The list of partner publishers that Meta shows in the Brand Safety and Suitability Centre, split by placement type.
**Precisely:** It holds only partners. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md)

<a id="purchase"></a>
### Purchase
**In plain words:** A sale credited to the ads.
**Precisely:** The home module gives no separate precise wording; the money side is the [purchase conversion value](14-glossary.md#purchase-conversion-value).
**Home:** [00-foundations](00-foundations.md)

<a id="purchase-conversion-value"></a>
### Purchase conversion value
**In plain words:** The money value of purchases.
**Precisely:** Purchase conversion value is the money value of those sales `[M]`.
**Home:** [00-foundations](00-foundations.md)

## Q

<a id="qualified-lead"></a>
### Qualified lead
**In plain words:** A lead that passed the business's own test.
**Precisely:** A lead that reached a stage the advertiser defines in its own sales process; Meta's "Qualified leads" metric is an estimate built from the advertiser's CRM events and is partly modelled `[M]`. The matching cost is the cost per qualified lead.
**Home:** [08-leads-messaging](08-leads-messaging.md)

<a id="quantity-to-sell"></a>
### Quantity to sell
**In plain words:** The number of units of a product that Meta may sell for you, held in the `quantity_to_sell_on_facebook` field, which replaces the older `inventory` field.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

## R

<a id="randomised-experiment"></a>
### Randomised experiment
**In plain words:** A test where people or places are assigned to test or control by chance, so the groups differ only by the ads.
**Precisely:** People (or places) are assigned to test or control by chance, so the two groups are alike on everything except the ads `[M]`; the reasoning for why this works is.
**Home:** [10-measurement](10-measurement.md)

<a id="ranking"></a>
### Ranking
**In plain words:** A careful scoring of the shortlist.
**Precisely:** Heavier models score the surviving candidates and produce the predictions (chiefly the estimated action rate and the ad quality, defined below) that feed the auction `[E]`. A recruiter who first screens thousands of CVs in seconds and then interviews a handful works in the same two-step way `[I]`.
**Home:** [01-system-model](01-system-model.md)

<a id="rate-limit"></a>
### Rate limit
**In plain words:** A cap on how many requests an app may make in a period; going over means waiting.
**Precisely:** [I]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="reach"></a>
### Reach
**In plain words:** How many people saw the ads.
**Precisely:** It is the number of Accounts Centre accounts (the Meta account identities that Meta counts as "people") that saw the ads at least once; it is estimated and based on sampled data `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="reach-and-frequency-buying"></a>
### Reach and frequency buying
**In plain words:** The older name for reservation buying, used until October 2023.
**Precisely:** [M][A]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="reconciliation"></a>
### Reconciliation
**In plain words:** Comparing what Meta reports with what the shop or another tool recorded, to learn whether a movement is real.
**Precisely:** A like-for-like comparison of the same period, currency and attribution rule `[P]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="replace-and-update"></a>
### Replace** and **update
**In plain words:** Replace means "this file is the whole truth"; update means "change only what is in this file".
**Precisely:** A replace upload adds new products, updates existing ones and deletes products missing from the file; an update upload only adds and updates and ignores what is missing `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="reservation"></a>
### Reservation
**In plain words:** You book a predicted amount of reach in advance at a CPM that stays fixed while the campaign is not paused; you are charged for impressions actually delivered, and delivery is not guaranteed at 100%.
**Precisely:** [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="restriction"></a>
### Restriction
**In plain words:** A limit Meta puts on an account, from a lower spend limit to a full ban.
**Precisely:** One of four documented kinds: lower daily spend limit or payment threshold, loss of some payment features, loss of some advertising features, or loss of the ability to advertise `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [11-diagnostics](11-diagnostics.md)

<a id="result"></a>
### Result
**In plain words:** One count of what the ad set was set up to achieve.
**Precisely:** It is the number of times an ad achieved the outcome selected by the objective and settings, counted under the ad set's attribution setting `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [01-system-model](01-system-model.md)

<a id="result-rate"></a>
### Result rate
**In plain words:** The share of impressions that produced a result: results divided by impressions.
**Precisely:** Result rate is results ÷ impressions `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="results"></a>
### Results
**In plain words:** One count of what the ad set was set up to achieve.
**Precisely:** It is the number of times an ad achieved the outcome selected by the objective and settings, counted under the ad set's attribution setting `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Same definition as:** [result](#result) · **Also in:** [01-system-model](01-system-model.md)

<a id="retargeting"></a>
### Retargeting
**In plain words:** Advertising to people who already visited, engaged with or bought from you.
**Precisely:** Retargeting (also called remarketing) means advertising to people who already visited, engaged or bought. Meta's own wording for the website case: people who visited the site in the last 30 days and have not converted `[M]`. These are practitioner words for two ends of the audience; Meta's current setup instead uses audience segments (engaged, existing customers, new), which the advertiser defines from custom audiences `[M]`.
**Home:** [05-audiences](05-audiences.md) · **Also in:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="retention-window"></a>
### Retention window
**In plain words:** How many days a person stays in an audience after the action that qualified them.
**Precisely:** Retention window is how many days a person stays in an audience after the qualifying action, counted in rolling days `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="retrieval"></a>
### Retrieval
**In plain words:** A quick shortlisting.
**Precisely:** The first stage of Meta's ads pipeline, which narrows tens of millions of eligible ads to a few thousand candidates for that request `[E]`. Then comes ranking: in plain words, a careful scoring of the shortlist; precisely, heavier models score the surviving candidates and produce the predictions (chiefly the estimated action rate and the ad quality, defined below) that feed the auction `[E]`. A recruiter who first screens thousands of CVs in seconds and then interviews a handful works in the same two-step way `[I]`.
**Home:** [01-system-model](01-system-model.md)

<a id="review-feed"></a>
### Review feed
**In plain words:** A file in which a platform or seller sends customer product reviews to Meta so they can show on the shop.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

<a id="roas"></a>
### ROAS
**In plain words:** How many dollars of sales came back for each dollar spent.
**Precisely:** Conversion value ÷ amount spent `[M]`.
**Home:** [00-foundations](00-foundations.md) · **Also in:** [04-bidding-budget](04-bidding-budget.md)

<a id="roas-goal"></a>
### ROAS goal
**In plain words:** "keep my return around this number".
**Precisely:** A ROAS goal tells the system to keep the average return on ad spend around the entered floor `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="robots-txt"></a>
### Robots.txt
**In plain words:** The public file on a website that tells crawlers what they may fetch; the documented way to block Meta's crawlers, with a delay of up to 24 hours.
**Precisely:** [P]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="robyn"></a>
### Robyn
**In plain words:** Meta's open-source marketing mix modelling code.
**Precisely:** [A]
**Home:** [24-reporting-brand-measurement](24-reporting-brand-measurement.md)

<a id="role"></a>
### Role
**In plain words:** What a person is allowed to do.
**Precisely:** On an ad account the three roles are Admin, Advertiser and Analyst `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="routing"></a>
### Routing
**In plain words:** The setting that decides which integration is primary, meaning it receives new or idle conversations, for each entry point.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="rule-of-thumb"></a>
### Rule of thumb
**In plain words:** A number advisers repeat without a documented basis, such as keeping frequency under three.
**Precisely:** A number advisers repeat without a documented basis, such as "keep frequency under three". Every numeric diagnostic threshold in this module other than Meta's own is one `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="rule-template"></a>
### Rule template
**In plain words:** A ready-made automated rule with recommended conditions and actions already filled in.
**Precisely:** `[M]`
**Home:** [01-system-model-update](01-system-model-update.md)

## S

<a id="safe-zone"></a>
### Safe zone
**In plain words:** The part of a tall screen where nothing covers your message.
**Precisely:** The area of a vertical ad that stays clear of the app's own buttons, captions and the screen edge. Meta says to keep critical text and visuals comfortably inside it, because devices taller than 9:16 may zoom the creative and crop the edges `[M]`. Numbers for it are in section 2.3.
**Home:** [06-creative](06-creative.md)

<a id="saved-audience"></a>
### Saved audience
**In plain words:** A stored set of demographics, interests and behaviours that you can reuse.
**Precisely:** Saved audience is a stored set of demographics, interests and behaviours for reuse `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="scaling"></a>
### Scaling
**In plain words:** Spending more while keeping results acceptable.
**Precisely:** Scaling means raising spend (and with it results) on a campaign or ad set; Meta publishes guidance on how to do it for goal-based strategies (gradually, after a stable period) but no step size `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [11-diagnostics](11-diagnostics.md)

<a id="scaling-ceiling"></a>
### Scaling ceiling
**In plain words:** The spend level beyond which extra money buys results at a much higher price.
**Precisely:** No Meta page names a ceiling; the only documented limit is that an ad set needs enough results to learn, which caps how many ad sets a budget supports `[M]` `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="scam-ad"></a>
### Scam ad
**In plain words:** An advertisement placed to defraud the person who sees it, for example one that points to a scam, phishing or malware link.
**Precisely:** [I]
**Home:** [27-recent-changes](27-recent-changes.md)

<a id="sdk"></a>
### SDK
**In plain words:** A bundle of ready-made code from another company that your developer places inside your app so the app can talk to that company's service.
**Precisely:** Here it means the Facebook SDK for iOS or Android (also called the Meta Business SDK), which records app events and sends them to Meta; Meta requires version 8.0 or later for iOS 14+ campaigns that use SKAdNetwork `[M]`. The plain-words explanation of what an SDK is comes from us `[I]`.
**Home:** [09-app](09-app.md)

<a id="seasonality"></a>
### Seasonality
**In plain words:** A regular, calendar-linked change in demand and competition, such as the weeks before Black Friday.
**Precisely:** A predictable rise or fall in auction prices and conversion behaviour tied to dates; Meta's own peak-season guidance is dated 21 October 2026, and measured seasonal figures come from practitioner panels `[M]` `[P]`.
**Home:** [11-diagnostics](11-diagnostics.md)

<a id="seed-audience"></a>
### Seed or source audience
**In plain words:** The group a new audience is copied from.
**Precisely:** Seed or source audience is the group it is copied from (the "origin" in the API)
**Home:** [05-audiences](05-audiences.md)

<a id="self-serve-ad-terms"></a>
### Self-Serve Ad Terms
**In plain words:** The two main contracts under which you buy ads.
**Precisely:** The Self-Serve Ad Terms (effective date 22 August 2025) govern ads bought through Meta's self-serve tools, as published on 30 November 2026 `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="sensitive-information"></a>
### Sensitive information
**In plain words:** Details about a person that you may not send to Meta through Business Tools.
**Precisely:** Meta's prohibited-information list: health, financial, consumer-report and other sensitive categories, children's data under 13, and identifiers such as social security or card numbers `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md)

<a id="server-event"></a>
### Server event
**In plain words:** An event sent by your server rather than by the browser.
**Precisely:** An event sent through the Conversions API; it is processed like a Pixel event once received `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="shop"></a>
### Shop
**In plain words:** It is a storefront inside Facebook and Instagram.
**Precisely:** A Meta-hosted storefront where catalog products are tagged in posts and browsed; since September 2025 a purchase from a Shop is completed on the seller's website `[M]`.
**Home:** [07-catalog-commerce](07-catalog-commerce.md)

<a id="signal"></a>
### Signal
**In plain words:** A message from outside Meta's apps that tells Meta what a person did.
**Precisely:** It is the shared name for data that businesses send to Meta through Meta's Business Tools (the Pixel, the Conversions API, the app SDK and offline uploads); Meta lists this off-Meta behaviour as one input to the estimated action rate `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="signals-gateway"></a>
### Signals Gateway
**In plain words:** A gateway you run that receives events from your site, can filter and route them, and sends them on to destinations such as Meta.
**Precisely:** [M]
**Home:** [02-signals-update](02-signals-update.md)

<a id="significant-edit"></a>
### Significant edit
**In plain words:** A change big enough that Meta restarts the learning phase.
**Precisely:** A change big enough that Meta restarts the learning phase `[M]`.
**Home:** [01-system-model](01-system-model.md)

<a id="skadnetwork"></a>
### SKAdNetwork
**In plain words:** Apple's own way of telling an ad network that an install came from its ad, without saying which person it was.
**Precisely:** It is Apple's attribution interface; for iOS 14+ app campaigns that use it, results come from Apple's SKAdNetwork reports, and Meta documents that each app is limited to 63 events in it `[M]`. The mechanism, in Apple's design as trade press describes it, is in section 2.6.
**Home:** [09-app](09-app.md)

<a id="special-ad-audience"></a>
### Special ad audience
**In plain words:** An audience made from a source audience for ads in a special ad category; new ones can no longer be created since 25 August 2022.
**Precisely:** `[M]`
**Home:** [05-audiences-update](05-audiences-update.md)

<a id="special-ad-category"></a>
### Special ad category
**In plain words:** A label you must put on a campaign when its ads concern housing, employment, financial products and services, or social issues, elections or politics, which switches on restricted targeting.
**Precisely:** A campaign-level declaration (field `special_ad_categories` in Meta's application programming interface, or API) whose categories are Financial products and services, Employment, Housing, and Social issues, elections or politics `[M]`.
**Home:** [13-policy-privacy](13-policy-privacy.md) · **Also in:** [05-audiences](05-audiences.md)

<a id="spending-limit"></a>
### Spending limit
**In plain words:** A ceiling on total spend for a campaign or an account.
**Precisely:** Spending limit is a ceiling on total spend for a campaign or an account `[M]`.
**Home:** [00-foundations](00-foundations.md)

<a id="spend-limit"></a>
### Spend limit
**In plain words:** A floor or a ceiling on what one ad set may spend inside a campaign budget.
**Precisely:** An ad set minimum (a target the system tries to reach, not a guarantee) or maximum (a cap over a Sunday-to-Saturday week), available only with a campaign budget `[M]`.
**Home:** [03-campaign-structure](03-campaign-structure.md)

<a id="split-test"></a>
### Split test
**In plain words:** Meta's developer-documentation name for a controlled comparison of two or more strategies, each shown to a separate part of the audience; the Help Centre calls the same idea an A/B test.
**Precisely:** `[M]`
**Home:** [10-measurement-update](10-measurement-update.md)

<a id="standard-event"></a>
### Standard event
**In plain words:** An event with a name Meta already knows.
**Precisely:** One of 17 named actions (Purchase, AddToCart, Lead and others) that Meta defines, with defined parameters; the reference page listing them was last updated on 2024-07-16 `[M]`.
**Home:** [02-signals](02-signals.md)

<a id="statistical-confidence"></a>
### Statistical confidence
**In plain words:** How sure the test is that the winner would win again.
**Precisely:** Meta says confidence describes how consistent the outcome would be if the test were repeated; a confidence of 65% or higher marks an A/B winner, and 90% or higher is treated as statistically reliable for lift tests `[M]`.
**Home:** [06-creative](06-creative.md)

<a id="statistical-significance"></a>
### Statistical significance
**In plain words:** How sure we can be that a gap between two groups is not just luck.
**Precisely:** Meta expresses it as "confidence", the probability that the outcome would repeat; it treats lift results at 90% or higher as reliable and an A/B winner at 65% or higher `[M]`. A confidence interval (Meta's Conversion Lift reports a 90% credible interval) is the range of values that the data fits `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="system-user"></a>
### System user
**In plain words:** A non-human identity in Business Settings, used so automation does not depend on one employee's login.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

## T

<a id="target-cost-per-acquisition"></a>
### Target cost per acquisition
**In plain words:** The most you can pay per customer and still make the profit you want.
**Precisely:** The most you can pay per customer and still make the profit you want `[I]`.
**Home:** [00-foundations](00-foundations.md)

<a id="target-cpa"></a>
### Target CPA
**In plain words:** The most you can pay per customer and still make the profit you want.
**Precisely:** The most you can pay per customer and still make the profit you want `[I]`.
**Home:** [00-foundations](00-foundations.md) · **Same definition as:** [target cost per acquisition](#target-cost-per-acquisition)

<a id="target-frequency"></a>
### Target frequency
**In plain words:** An aim for the average number of times per week people see the ad, recommended for campaigns of seven days or longer.
**Precisely:** [M]
**Home:** [20-awareness-reach](20-awareness-reach.md)

<a id="targeting"></a>
### Targeting
**In plain words:** Telling Meta who may see the ad.
**Precisely:** The set of choices at ad set level (location, age, gender, languages, interests, custom audiences and so on) that decide which people are eligible for the ad set's ads `[M]`.
**Home:** [05-audiences](05-audiences.md)

<a id="control-group"></a>
### Test group and control group
**In plain words:** The people who may see the ads and a matched set who may not.
**Precisely:** In a lift test the test group is eligible to; the difference in outcomes is the incremental effect `[M]`.
**Home:** [10-measurement](10-measurement.md)

<a id="text-generation"></a>
### Text generation
**In plain words:** An Advantage+ creative feature that takes your own primary text and headline and proposes up to five alternative wordings of each.
**Precisely:** `[M]`
**Home:** [06-creative-update](06-creative-update.md)

<a id="thread-control"></a>
### Thread control
**In plain words:** Decides, for one conversation, which participant owns it and may reply; actions are `pass`, `release` and `take`.
**Precisely:** [M]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="thruplay"></a>
### ThruPlay
**In plain words:** A view that reached the end or at least 15 seconds.
**Precisely:** The number of times a video was played to completion or for at least 15 seconds `[M]`. The ThruPlay performance goal has a 6-second version as well.
**Home:** [06-creative](06-creative.md) · **Also in:** [00-foundations](00-foundations.md)

<a id="tool-call"></a>
### Tool call
**In plain words:** One request an agent makes to one named tool on a server, such as listing the ads in an account.
**Precisely:** [I]
**Home:** [26-ai-tools-automation](26-ai-tools-automation.md)

<a id="topic-exclusion"></a>
### Topic exclusion
**In plain words:** A control that keeps ads away from content on chosen subjects.
**Precisely:** It covers four topics and applies only at ad account level. [M]
**Home:** [22-placements-brand-safety](22-placements-brand-safety.md) · **Also in:** [05-audiences-update](05-audiences-update.md)

<a id="total-value"></a>
### Total value
**In plain words:** A single score for "how good is it to show this ad to this person right now".
**Precisely:** It is the auction score; Meta says it combines three things `[M]`: the bid, the estimated action rate and ad quality.
**Home:** [01-system-model](01-system-model.md)

<a id="traffic"></a>
### Traffic
**In plain words:** The objective for sending people to a destination.
**Precisely:** Its conversion location is Website, App or Messenger, and Instagram profile visits and calls are also set up under it. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

## U

<a id="under-delivery"></a>
### Under-delivery
**In plain words:** An ad set that spends less than it was given, or buys fewer results than the budget should buy.
**Precisely:** Spend persistently below budget (or results below what budget ÷ cost per result implies) while the ads are approved and switched on; Meta's own use of the word is tied to cost controls and it gives no percentage `[I]`.
**Home:** [11-diagnostics](11-diagnostics.md)

## V

<a id="value-optimisation"></a>
### Value optimisation
**In plain words:** Asking the system to find people likely to spend more, not just people likely to buy.
**Precisely:** Value optimisation is the performance goal "Maximise value of conversions", in which delivery is optimised toward the sum of the `value` sent with conversion events; it needs a conversion event that sends value and currency and a minimum recent volume of events with different values `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md) · **Also in:** [09-app](09-app.md)

<a id="value-optimisation-for-profit"></a>
### Value optimisation for profit
**In plain words:** Telling Meta how much profit each product makes, through a margin per product in the catalog feed, so that delivery aims at profit rather than revenue.
**Precisely:** `[M]`
**Home:** [07-catalog-commerce-update](07-catalog-commerce-update.md)

<a id="value-rule"></a>
### Value rule
**In plain words:** An instruction to bid more or less for people who match a description, such as a location or a device.
**Precisely:** A value rule raises or lowers the bid by a percentage for people matching up to four criteria (age, gender, location, operating system, device platform, audience label, placement, conversion location); rules are collected in a rule set saved on the ad account and attached to ad sets `[M]`.
**Home:** [04-bidding-budget](04-bidding-budget.md)

<a id="value-set"></a>
### Value set
**In plain words:** A group of at least four distinct purchase ranges, each with a minimum and maximum, that lets Meta see roughly how big a purchase was when exact amounts are hidden.
**Precisely:** `[M]`
**Home:** [09-app-update](09-app-update.md)

<a id="variant"></a>
### Variant
**In plain words:** One version of an idea that differs from its siblings in a smaller way: a new opening, a different crop, other words.
**Precisely:** A practitioner term; one vendor counts about three to five ads per concept produced by hook swaps, opening-frame changes, aspect-ratio adaptations and copy variants `[P]`. Meta does not define "concept" or "variant".
**Home:** [06-creative](06-creative.md)
**See also:** [Product variant](#product-variant) (the catalog sense)

<a id="vat"></a>
### VAT
**In plain words:** Value-added tax, a tax on goods and services that sellers add to the price.
**Precisely:** Whether and how it applies depends on the country in the account's Sold-to address and on tax numbers given. [M]
**Home:** [25-admin-billing](25-admin-billing.md)

<a id="video-play"></a>
### Video play
**In plain words:** A counted start of a video.
**Precisely:** Video play is a counted start of a video.
**Home:** [00-foundations](00-foundations.md)

<a id="video-view"></a>
### Video view
**In plain words:** A counted play of a video ad.
**Precisely:** The two goal types in the platform's setup pages are ThruPlay and 2-second continuous video views. Video views is no longer a standalone objective; it is chosen through Awareness or Engagement. [M]
**Home:** [21-traffic-engagement](21-traffic-engagement.md)

<a id="view-through"></a>
### View-through attribution
**In plain words:** Conversions that follow seeing an ad without clicking, counted within one day of the impression.
**Precisely:** It counts conversions within 1 day after an impression `[M]`.
**Home:** [10-measurement](10-measurement.md)

## W

<a id="website-custom-audience"></a>
### Website custom audience
**In plain words:** An audience of people your Pixel recorded visiting pages or doing events on your site.
**Precisely:** Website custom audience is built from people recorded by your Pixel as visiting pages or doing events on your site.
**Home:** [05-audiences](05-audiences.md)

<a id="whitelisting"></a>
### Whitelisting
**In plain words:** The older industry word for getting a creator's permission to run ads from their handle.
**Precisely:** Current Meta pages say "permission" and "allowlist"; the older word is explanation only. [I]
**Home:** [23-creators-branded-content](23-creators-branded-content.md)

<a id="with-issues-ad-object"></a>
### With-issues ad object
**In plain words:** A campaign, ad set, ad or creative for which post-processing failed (`effective_status` value `WITH_ISSUES`, with the error in `issues_info`).
**Precisely:** `[M]`
**Home:** [11-diagnostics-update](11-diagnostics-update.md)

## X

*No terms in this glossary start with X.*

## Y

*No terms in this glossary start with Y.*

## Z

*No terms in this glossary start with Z.*

## 0-9

<a id="3-second-video-play"></a>
### 3-second video play
**In plain words:** A view that lasted at least three seconds.
**Precisely:** The number of times a video played for at least 3 seconds, or nearly its full length if it is shorter than 3 seconds (Meta's help counts 97% of the length for such videos), with replays excluded per impression `[M]`.
**Home:** [06-creative](06-creative.md)

## Acronyms

- **AAC**: Advantage+ app campaigns (legacy type). → [legacy-campaign-types](#legacy-campaign-types)
- **ABO**: ad set budget (testing with ad-set-level budgets). → [ad-set-budget](#ad-set-budget)
- **AEM**: Aggregated Event Measurement. → [aggregated-event-measurement](#aggregated-event-measurement)
- **AEO**: App event optimisation. → [app-event-optimisation](#app-event-optimisation)
- **AOV**: average order value. → [average-order-value](#average-order-value)
- **API**: application programming interface. → [conversions-api](#conversions-api)
- **ASC**: Advantage+ shopping campaigns (legacy type). → [legacy-campaign-types](#legacy-campaign-types)
- **ATT**: App Tracking Transparency (the Apple permission prompt). → [app-tracking-transparency](#app-tracking-transparency)
- **CAC**: customer acquisition cost. → [cac](#cac)
- **CAPI**: Conversions API. → [conversions-api](#conversions-api)
- **CBO**: campaign budget optimisation (Advantage+ campaign budget's older name). → [campaign-budget](#campaign-budget)
- **CPA**: cost per action or cost per acquisition. → [cost-per-result](#cost-per-result)
- **CPC**: cost per click. → [cpc](#cpc)
- **CPL**: cost per lead. → [cost-per-lead](#cost-per-lead)
- **CPM**: cost per thousand impressions. → [cpm](#cpm)
- **CRM**: customer relationship management. → [crm](#crm)
- **CTA**: call-to-action (the button). → [creative](#creative)
- **CTR**: click-through rate. → [ctr](#ctr)
- **DMA**: Digital Markets Act. → [dma](#dma)
- **EEA**: European Economic Area. → [less-personalised-ads](#less-personalised-ads)
- **EMQ**: Event Match Quality. → [event-match-quality](#event-match-quality)
- **GDPR**: General Data Protection Regulation. → [gdpr](#gdpr)
- **GTIN**: Global Trade Item Number. → [gtin](#gtin)
- **IF**: incrementality factor. → [incrementality-factor](#incrementality-factor)
- **LDU**: Limited Data Use. → [limited-data-use](#limited-data-use)
- **LTV**: lifetime value. → [09-app](09-app.md)
- **MCP**: Model Context Protocol. → [ads-mcp-server](#ads-mcp-server)
- **MER**: total revenue divided by total marketing spend. → [mer](#mer)
- **MMM**: marketing mix model. → [marketing-mix-model](#marketing-mix-model)
- **MMP**: mobile measurement partner. → [mobile-measurement-partner](#mobile-measurement-partner)
- **nCAC**: new-customer acquisition cost. → [cac](#cac)
- **ROAS**: return on ad spend. → [roas](#roas)
- **ROI**: return on investment. → [roas](#roas)
- **SDK**: software development kit. → [sdk](#sdk)
- **SKAN**: SKAdNetwork (Apple's attribution interface). → [skadnetwork](#skadnetwork)
- **UGC**: user-generated content. → [06-creative](06-creative.md)
- **UTM**: tags added to a link's address so that a visit can be traced. → [10-measurement](10-measurement.md)
