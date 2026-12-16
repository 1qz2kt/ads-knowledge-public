# 02 — Signals and conversion tracking

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (6 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (hashing rules, modelling threshold and store visits corrected from Google pages, G-08; earlier on 2026-12-16: two sub-sections moved, 2 statements corrected; see section 8)

**Where this sits:** This module sits between understanding how Google decides who sees your ad and deciding how much to bid. Bidding can only learn from outcomes it can see, and this module is about making those outcomes visible and correct.
**Read first:** [00 — Foundations](00-foundations.md), [01 — How delivery works](01-system-model.md)
**After this you can:**
- Set up a conversion action and decide whether it should be primary or secondary.
- Install the Google tag (directly or through Tag Manager) and add enhanced conversions and a transaction ID.
- Send offline, store and CRM results back to Google without counting them twice.
- Explain what consent mode changes and what Google models when visitors say no.
- Work through a checklist when conversions drop to zero or look doubled.

## 1. The idea in plain words

Picture a shop owner who pays for a sign on a busy street. People read the sign, walk in, and some of them buy. If the owner never writes down who came in because of the sign, there is no way to know whether the sign is worth paying for, or whether to put up a second one.

Google Ads has the same problem. Its automated bidding is a very fast learner, but it only learns from what you tell it counts as a good result. That result is the "conversion": a purchase, a sign-up, a phone call. Everything in this module is about getting those results to Google, correctly and once each.

The story usually runs in this order. First you decide which actions matter and give each one a name inside Google Ads. Then a small piece of code on your website, the tag, reports each time one of those actions happens. Because browsers and privacy settings can break the link between a click and the later purchase, you add backup ways to make that link: sending scrambled customer details, or routing the tag through your own domain. Many of the best outcomes happen away from the website, such as a sales call that closes weeks later or a purchase in a shop, so you send those back afterwards too. Visitors can refuse tracking, and consent settings control what Google may collect; where it cannot observe, it estimates.

Then comes the part that trips up beginners: the numbers can go wrong in two opposite ways. Count too little and the system thinks your ads do not work, so it spends less on them. Count the same sale twice, from the tag and again from an upload, and the system thinks your ads work better than they do, so it spends more on them. Both mistakes teach bidding the wrong lesson, and they cost real money.

You do not need to be an engineer to run this well. You need to know what each piece is for, what a healthy setup looks like, and which checks to run first when something looks off. That is what the sections below give you.

### Key terms used in this module

- [**conversion action**](14-glossary.md#conversion-action): one named outcome you want after an ad, set up so each occurrence is counted. Precisely, the unit Google Ads reports and optimizes per action, with a category, source, count setting, value setting and Primary or Secondary status. [M]
- [**primary conversion**](14-glossary.md#primary-conversion): an outcome bidding is allowed to chase. Precisely, an action that appears in the main conversion columns and is used for bidding optimization. [M]
- [**secondary conversion**](14-glossary.md#secondary-conversion): an outcome you only watch. Precisely, an action recorded for observation that does not steer bidding. [M]
- [**tag**](14-glossary.md#tag): a small piece of code on a web page that tells a service what happened there. Precisely, code that sends information about activity on the page. [M]
- [**Google tag**](14-glossary.md#google-tag): Google's one tag for the whole site. Precisely, a single installation that can feed several Google products, called destinations, such as a Google Ads account or a Google Analytics property. [M]
- [**container**](14-glossary.md#container): the box that holds your tags. Precisely, the package of tags, triggers and variables installed on the website once, with settings and permissions at container level. [M]
- [**trigger**](14-glossary.md#trigger): the rule for when a tag fires, such as on every page or when the order-confirmation page loads. [I]
- [**Google tag gateway**](14-glossary.md#google-tag-gateway): a way to send tag data through your own domain first. Precisely, routing measurement requests through your own first-party infrastructure, usually a CDN, so browsers and blockers treat them less strictly. [M]
- [**content delivery network (CDN)**](14-glossary.md#content-delivery-network-cdn): a network of servers in front of your website that delivers pages from servers close to each visitor. [M]
- [**GCLID**](14-glossary.md#gclid): the ticket number of an ad click. Precisely, the Google click ID added to the landing-page address when auto-tagging is on, kept for 90 days for imports. [M]
- [**first-party data**](14-glossary.md#first-party-data): what your customers give you directly, such as an email address on a checkout form. [M]
- [**PII**](14-glossary.md#pii): personally identifiable information, meaning data that can identify a person, such as a name, email address or phone number. Must not be passed to Google through tags or URLs unless a feature is designed for it. [M]
- [**hashing**](14-glossary.md#hashing): scrambling text one way so it cannot be read back. Precisely, the same input always gives the same output, so two parties can match records without sharing the readable value. [I]
- [**SHA256**](14-glossary.md#sha256): the scrambling method Google requires, which outputs a 64-character hexadecimal string. [M]
- [**enhanced conversions**](14-glossary.md#enhanced-conversions): a backup way to tie a conversion to an ad. Precisely, the tag also sends hashed first-party data, which Google matches to signed-in Google accounts. [M]
- [**enhanced conversions for leads**](14-glossary.md#enhanced-conversions-for-leads): the same idea for leads. Precisely, the tag captures hashed contact details at form submission and you later upload the same hashed details with the sale. [M]
- [**transaction ID**](14-glossary.md#transaction-id): the order number that prevents double counts. Precisely, a unique label for one purchase or lead that lets Google treat a repeated report of it as a duplicate. [M]
- [**conversion adjustment**](14-glossary.md#conversion-adjustment): a correction to a conversion already recorded. Precisely, RESTATE changes the value but not the count, and RETRACT withdraws the conversion. [M]
- [**offline conversion import**](14-glossary.md#offline-conversion-import): sending results that happen away from the website back to Google Ads after the fact, linked to the click that started them. [M]
- [**Data Manager**](14-glossary.md#data-manager): Google's single place for connecting and uploading first-party data sources (Tools > Data manager). [M]
- [**consent mode**](14-glossary.md#consent-mode): settings that let Google's tags read the visitor's banner answer and behave accordingly. Precisely, when consent is denied tags stop storing cookies and send cookieless pings instead. [M]
- [**key event**](14-glossary.md#key-event): a Google Analytics event you mark as important, earlier called a goal, which can be imported into Google Ads as a conversion action. [M]

## 2. Mechanics

### 2.1 Conversion tracking basics

Advertising on Google only improves if the system can see what happened after someone clicked an ad. This section explains the unit Google Ads uses to record that: the conversion action. It covers what a conversion action is, where its data can come from, which actions steer bidding and which only report, how actions are grouped into goals, and how to check that one is working. Later sections of this module cover the tag, enhanced conversions, imports, consent and diagnostics in detail.

#### What a conversion action is

A **[conversion action](14-glossary.md#conversion-action)** is one named thing you want people to do after seeing or clicking your ad, set up in Google Ads so that each occurrence is counted. Examples the help pages give are a purchase, a sign-up, a phone call, a newsletter sign-up and a lead form. You can create several actions of the same kind, for example one for a newsletter sign-up and one for a lead form, so that each is counted and reported on its own [M]. Each action has a name, a category, a source (where the data comes from), a count setting, a value setting and a Primary or Secondary status. Those settings are explained below.

The reason the action is the unit, and not "conversions" in general, is that Google Ads reports and optimizes per action. If a sign-up and a purchase were mixed into one action, the account could not tell them apart in reports, could not give them different values, and could not bid toward one while only observing the other. The practical rule that follows is to create a separate conversion action for each stage of the funnel, such as qualified leads and closed leads [M].

Two vocabulary points used throughout this module:

- A **[tag](14-glossary.md#tag)** is a small piece of code on a web page that sends a signal to Google when something happens on that page. The **[Google tag](14-glossary.md#google-tag)** is Google's current single tag for this job; the older, separate conversion tracking tag still works, but Google recommends the Google tag for more accurate measurement [M]. Section 2.2 covers it in full.
- A **[GCLID](14-glossary.md#gclid)** (Google click identifier) is the identifier Google attaches to a click on your ad. It is required for Google Ads website conversion tracking [M]. Section 2.9 covers it in the context of offline data.

Sources: F181, F7, F198, F225

#### Where conversion data can come from

A conversion action has a source. The help pages describe these routes.

| Source | What it means | What the help pages say |
|---|---|---|
| Website, with code | A tag on your site fires when the action happens | The event snippet must be installed on the conversion page itself, the page a visitor reaches after completing the valued action, such as a thank-you page. Place the Google tag first and then any event snippets between the head tags of the conversion page. [M] |
| Website, by URL (codeless) | Google Ads counts a visit to a URL you type into the action settings | The exact URL must be entered in the conversion action settings. Values can then only be static ones set in the interface. [M] |
| Website, click on a button or link | The action counts a click rather than a page load | An additional piece of code must be added to the button or link; without it conversion tracking does not work. [M] |
| App | Data comes from an app, for example through Firebase | For Firebase purchase tracking: set the action category to purchase, the Firebase event to purchase, the source to Firebase, and make the action biddable as a primary conversion action. [M] |
| Calls | Phone calls to your ads | A call analytics provider receives data only for calls to ads that use its own number, not for all calls to the account. Call details forwarding is turned on with the setting "Send real-time information about my calls". [M] |
| Import | Data from outside Google Ads (offline systems, Salesforce, Google Analytics) is uploaded or connected | Offline click tracking needs an action whose source is Import from clicks; offline call tracking needs Import from calls. [M] |

Conversion tracking can be set up in two ways: create a conversion action, or set up your Google tag [M]. If a site links its Google Ads account to a shop or app platform, purchase, add to cart and checkout started become the suggested default conversion actions and are set as the account default [M].

Two cautions on the website source:

- The conversion page must be where the snippet lives. If the snippet sits inside an iframe (a page embedded in another page), Google cannot determine the parent page's location, and the webpages report may show Unknown or Webpage unknown when the URL is unavailable or limited [M].
- Do not deploy the conversion tracking tag through another tag, because its cookies would then not be first-party [M]. Conversion tracking on a third-party domain will not work long-term unless that third party implements sitewide tags [M].

Sources: F188, F199, F182, F189, F200, F41, F34, F223, F224, F5, F54, F113, F104, F105, F106, F210, F211

#### How to create one

1. In Google Ads open Goals, then Summary.
2. Choose the button to create a new conversion action (the help pages name it "+ Create conversion action" on some pages and "New conversion action" on others) [M].
3. Choose the source, then set the category, value, count and Primary or Secondary status.
4. For website tracking, install the code or enter the URL. Conversion tracking has to be set up on the website before the Google tag setup in Google Ads [M].

For offline or imported data you can create the action first and connect the data source afterwards. The action needs a connected data source before Google Ads can receive and record offline conversion data [M]. After creating an import action, wait 4 to 6 hours before uploading conversions to it [M].

Sources: F71, F79, F107, F110, F138, F144, F193

#### Primary and secondary conversions

Every action is set to one of two statuses, and the difference decides what the action does.

- A **[primary conversion](14-glossary.md#primary-conversion)** is an action that bidding is allowed to learn from and optimize toward. Only actions set to Primary appear in the main reporting columns and are used for bidding optimization [M].
- A **[secondary conversion](14-glossary.md#secondary-conversion)** is an action that is recorded for observation only. It does not steer bidding [M]. Google itself creates some actions as secondary: extra app conversion actions created through a linked app are secondary and do not affect bidding [M].

Why the system works this way: bidding strategies chase whatever they are told counts. If every action were primary, a page-view action and a purchase action would pull the algorithm equally. The Primary and Secondary switch lets you keep measuring something without asking the algorithm to buy more of it. Google states the risk plainly: bidding optimized only for upper-funnel web actions, such as form fills, can lead Smart Bidding to chase leads that do not become paying customers [M].

Where it appears: in the conversion action settings and in the conversion actions table under Goals. The decision it drives is which actions you promote to Primary. Track primary actions such as sales or sign-ups first and secondary actions such as page views afterwards [M].

Common mistakes and the rules that prevent them:

- Two Purchase actions both set to Primary after a migration. Keep only one Purchase action as Primary by setting older duplicates to Secondary [M].
- Switching biddable conversions by deleting the old action. The help pages say to mark the old action Secondary and the new one Primary [M].
- Leaving a legacy tag on pages after adding a new one. Legacy conversion tags must be removed from converting pages to avoid double counting [M]. Section 2.6 covers duplicate counting in detail.

Sources: F82, F207, F114, F2, F156, F40, F94, F208

#### What Smart Bidding learns from

**Smart Bidding** is the family of Google Ads bidding strategies that use machine learning to set each bid at auction time, based on conversion data you give Google. The help pages say two things about its inputs.

First, Smart Bidding learns across all conversion actions reported in the Conversions column, even when they have different goals or bidding strategy types [M]. Second, primary conversions that are not reported in the Conversions column may still be used as a signal to improve bidding [M]. So the set of primary actions, not the number of campaigns, defines what the algorithm sees.

It follows that the quality of the signal matters more than campaign structure. Automated bidding does not require separate campaigns or ad groups for each keyword match type, geo or device [M]. Google's advice is to import your best source-of-truth data into Google Ads to use auction-time bidding [M]. With Smart Bidding, broad match keywords let Google's AI find additional queries that help reach your objectives [M].

If you change the conversion tracking code, allow the algorithm at least 2 weeks to readjust, and do not remove or move conversion tracking code while a campaign is running [M]. This advice comes from the hotel-ads help page and is stated there for that product; as an account-wide rule the pages do not repeat it, so treat it as guidance for any change to the signal rather than a measured figure.

Sources: F171, F172, F183, F184, F185, F220, F222

#### How goals group actions

A conversion goal is a bundle of conversion actions of the same kind (for example Purchase or Submit lead form). Goals let campaigns choose which kinds of results to optimize for. The help pages give these rules:

- Each conversion goal should have at least one primary conversion action [M].
- Do not put actions under goals without semantic meaning, such as Other or Page View, when a matching goal exists [M].
- To move an action, open its 3-dot icon and choose Change to another conversion goal [M].
- Campaigns can use the account's goals or campaign-specific goals. Under Change Goal settings, a campaign can use campaign-specific goals and you choose them. Remove Goals removes goals only from campaigns that use campaign-specific goal settings [M].
- Changing conversion goals can change campaign optimization and reporting. If a goal stops following best practices after a change, fix that goal [M].

Where it appears: Goals, then Summary, and the 3-dot menu on each action. The decision it drives is which results a campaign is asked to buy. The most common mistake is moving an action into a different goal on a live account without expecting the optimization and reporting to shift.

Sources: F69, F68, F64, F66, F67, F61, F65

#### Count and value

Two settings control how many conversions are recorded and what each is worth.

**Count.** A count setting of One counts only one conversion per ad interaction [M]. Worked example: a visitor clicks an ad, submits the lead form, goes back and submits it again. With One the action records 1 conversion for that interaction, not 2 [M]. The help pages shown here describe only the One setting.

**Value.** Each action can be given a value so that Google can tell which actions matter more. Example from the help pages: valuing calls at $5 and sign-ups at $20 means sign-ups are worth 4 times as much as calls [M]. Applied to a week with 30 calls and 10 sign-ups, the reported value would be 30 × $5 + 10 × $20 = $350 [I].

The kind of tracking limits the kind of value:

| Setup | Value options |
|---|---|
| Website action set up with a URL (codeless) | Only static values set in the interface; different values per conversion cannot be set [M] |
| Website action set up with the conversion event snippet | Different values per conversion are available [M] |
| No value | Allowed, but the page says it is not recommended [M] |

For different customers buying at different prices, assign transaction-specific values to each action if you want to maximize revenue [M]. Every conversion event should pass transaction-specific values and a valid ISO currency code if you will measure value or return on ad spend [M]. A **[transaction ID](14-glossary.md#transaction-id)** is a unique identifier for one purchase (an order number); an order ID used in adjustments must be unique and must match the ID recorded with the original conversion [M].

Value rules adjust values after the fact. An account-level value rule applies to every conversion action in the account; a campaign-level rule applies only to actions in the selected campaign; a campaign-level rule's primary condition can be Device, Location, Audience or Itinerary [M].

Value-based bidding, which uses these values, can be launched immediately or tested first in a small-scale campaign experiment [M]. In one Google customer case, it was reported to raise card bookings by 27% and cut cost per booked card by 7% [M]. This is one reported case, not a typical result.

Sources: F55, F42, F43, F44, F45, F46, F157, F30, F202, F117, F118, F119, F97, F98

#### Keeping web and app separate

Use separate conversion actions for web and app conversions [M]. If one action records both website and app conversions, an incorrect-setup alert appears [M]. The App Tracking Transparency policy governs offline data from apps [M]. For measurement studies, matching Android and iOS app actions should sit under the same goal with identical Primary and Secondary settings, and web and app conversions tracked together in one action cause the study to drop all data [M]. If the Google Ads account stays actively connected in the app settings, no action is needed for app-based conversion measurement [M]. Set app conversion windows equal to web windows so app conversions do not take longer to appear in metrics [M].

Sources: F14, F17, F70, F25, F27, F115, F153

#### Account level: manager account or single account

Conversion tracking cannot be mixed between manager (MCC) level and child account level [M]. Offline tracking should be set up at the same level as the existing online tracking [M]. Without cross-account conversion tracking, import actions must be created in each individual account [M]. Section 2.17 covers cross-account tracking.

Sources: F8, F9, F10

#### Checking that an action is recording

1. Open Goals, then Summary [M].
2. Read the Tracking status column. A conversion action with an arrow icon reads Recording conversions [M].
3. Open the conversion actions table and check the Status column to confirm a new action is recording data [M].
4. For imports, use the All conv. (by conv. time) column to check whether imports are working; it is also the column to use when comparing with systems that report by conversion time, and the recommended way to check offline accuracy in the Campaigns report segmented by conversion action [M].
5. For website actions, each action has its own webpages report [M]. Google Tag Assistant for Chrome is recommended for troubleshooting the tag [M].

Why conversion time matters: Google Ads by default reports a conversion on the day of the ad interaction, while many outside systems record it on the day it happened. The "by conv. time" column aligns with the second kind, so totals for a given day can differ between systems without anything being broken [I]. Section 2.5 covers tag diagnostics and section 2.18 the full checklist.

Sources: F38, F12, F39, F83, F100, F4, F104, F186

#### Changing and removing actions

Clicking Remove archives or removes the conversion action. Removed actions are hidden from the conversions table by default, archived, and can be re-enabled at any time [M]. One page says a removed website conversion cannot be restored to reports [M]; the pages shown here do not say how these two statements fit together. Deactivating conversion tracking may severely hurt performance unless it was set up manually [M]. A conversion that has been retracted can no longer be adjusted [M].

Sources: F62, F63, F201, F123, F6

#### Common mistakes in this section

- Making every action Primary, so bidding chases cheap upper-funnel events [M].
- Two primary Purchase actions, or old and new tags both firing [M].
- Mixing web and app in one action [M].
- Putting actions in a goal with no meaning such as Other, when a matching goal exists [M].
- Creating an action at the wrong level (manager versus child) [M].
- Expecting per-conversion values from a codeless URL action [M].

Sources: F2, F40, F208, F17, F68, F8, F44

### 2.2 The Google tag

#### What the Google tag is
A [**tag**](14-glossary.md#tag) is a small piece of code placed on a web page that sends information about what happens on that page to a service. The [**Google tag**](14-glossary.md#google-tag) is Google's single tag for this job: one installation on a website that can feed several Google products at once. [M] The products that receive its data are called **destinations**. A destination is an account or configuration in a Google product, for example a Google Ads account or a Google Analytics property. [I] One of the four destination types is a Floodlight configuration, which is used in Campaign Manager 360 and Display & Video 360. [M]

Because one tag can serve the whole website and many destinations, you do not need a separate tag per product. [M] If you use both Google Ads and Google Analytics, one installation is enough and the second product is added later as a destination. [M] One page of material says to set the tag up in only one of the two products when you use both. [M] The two statements agree: install once, then attach the other destination. [I]

Every Google tag has an ID, and the format tells you what kind of destination it is. Setup steps differ by ID type, so you follow the instruction set that matches your tag. [M] The formats the help pages name are `G-` (Google Analytics), `AW-` (an Ads-specific measurement ID, also used in the example `AW-456`) and `DC-`. [M] A container of the Tag Manager product (section 2.3) has its own ID that begins `GTM-`. [M] The tag ID is shown under "Google tag" on the left side of the Google tag section in Google Ads or Google Analytics, and it can be found in Google Ads, Google Analytics, Campaign Manager 360 and Google Tag Manager. [M]

Sources: F232, F284, F285, F333, F395, F334, F420, F474, F486, F551, F565, F573, F574, F604

#### What the tag does when a page loads
When the Google tag fires on a page, it automatically sends the current page URL to Google. [M] The page view event is always detected on each page load and cannot be turned off. [M] All automatic event types are on by default. [M] Automatic event detection is configured once per tag, so turning it off stops every product and account that uses that tag from receiving the associated data. [M]

Two measurement defaults live in the tag settings. The session timeout is 30 minutes and the engaged-session threshold is 10 seconds; both can be changed. [M] In plain terms, a visitor who is inactive for longer than the timeout starts a new session when they return, and a visit shorter than the threshold does not count as engaged by default. [I] For example, a visitor who reads a page for 8 seconds and leaves has not met the default 10-second threshold. [I]

The tag only collects data where it is deployed: Google products collect data only on pages where the associated tag is present. [M] A page without the tag cannot be used to target or exclude users specifically. [M] This is why the help pages say the tag must be on every page for accurate measurement. [M] One page says the tag is not strictly required on every page but is recommended on all of them. [M] The practical reading is that any page without the tag is a blind spot for measurement and audiences. [I]

Data collection may take up to 30 minutes to start after the tag is installed. [M]

Sources: F271, F272, F273, F274, F298, F307, F328, F419, F511, F512, F513, F561

#### Where the tag's settings live
The Google tag screens let you change measurement features without adding code after the initial setup. [M] A change to tag settings, or to a Tag Manager container's settings, affects all associated destinations. [M] To change something for only one destination you edit that destination tag's parameters, which overrides the tag-wide setting. [M]

The settings are opened from different places depending on the product. Click "Show all" in the settings to see every setting. [M]

| Product | How to reach the Google tag settings |
|---|---|
| Google Ads | Open **Data Manager** from the Tools menu, then **Manage** under Google tag. A further page says to click Manage, then Admin. [M] |
| Campaign Manager 360 | Open Data manager, then Manage under Google tag. [M] |
| Google Analytics | Admin, then Data Streams, then click a stream to see both the Analytics settings and the Google tag settings. This needs the Editor role or above at property level. [M] |
| Google Tag Manager | The Google tags page is opened from the All accounts screen. Tag IDs appear there only if you manage a Google Ads, Analytics or Google tag in a container. [M] |

**Data Manager** is the area of Google Ads where data connections, including Google tag settings and destinations, are managed. [M] Google tag settings for enhanced conversions are now global across all conversion actions rather than set per action. [M]

Sources: F267, F268, F269, F270, F283, F300, F371, F372, F401, F402, F440, F549, F550, F557, F619

#### Who can change the tag: roles and permissions
Access to Google tag settings can be managed separately from access to other Google products. [M] The tag has two roles (Administrator and User) and two permissions (Publish and Read). [M] A user who can administer the tag gets a role of Administrator or User and a permission of Publish or Read; a user who can only edit tag settings gets a permission only. [M]

Users with Read or Publish permission cannot manage users, add or remove destinations, or combine or split tags unless they also hold the Administrator role. [M]

When a tag has one destination, users inherit their tag access from their access in that product. [M]

| Access in the product | Role on the tag | Permission on the tag |
|---|---|---|
| Google Ads Admin | Administrator | Publish |
| Google Ads Standard | User | Publish |
| Google Ads Read only | User | Read |
| Google Ads Billing | none | none |
| Google Analytics Editor (property) | User | Publish |
| Google Analytics Analyst (property) | User | Read |
| Campaign Manager 360 Full access | Administrator | Publish |

[M] With several destinations, users inherit the role and permission that match their access level on each destination. Inherited users are not listed one by one; each destination appears as a single row. Adding a user directly to a tag with several destinations, or editing a directly added user, requires the Administrator role. [M]

Two cautions follow. First, add at least one more administrator, because with only one you may lose access to your tags if that person becomes unavailable. [M] Second, if the Campaign Manager 360 support setting is on, Google support representatives receive admin access to the tag. [M]

Sources: F236, F246, F247, F248, F249, F250, F251, F252, F253, F254, F255, F256, F257, F258, F259, F260, F261, F262, F264, F556, F558

#### Combining tags, deleting and restoring, change history
**Combining.** Two Google tags can be combined so one tag serves the destinations of both. Only a user with the Administrator role can combine tags, and a combination cannot be undone. [M] Only Google tags (gtag.js) can be combined; a Tag Manager container or a legacy tag such as keyevent.js cannot. [M] If the two tags have different on-page configurations, only the first config command on the page is processed and later ones are ignored. [M] An option to ignore duplicate on-page configuration instances is in the Manage Google tag section of the Admin tab. [M] Google recommends not combining two tags whose configurations differ significantly if you want to keep their settings separate. [M]

**Destinations.** Only Administrators can add or remove destinations. [M] Adding a destination to a tag removes it from any other tag that currently has it. [M] Every destination must be linked to a tag, though a tag can exist with no destinations. [M] Users see only the destinations where they have administrator access. [M] A tag ID can be assigned to a new tag, which lets you create a new tag from an existing tag's ID. [M]

**Deleting and restoring.** A Google tag can only be deleted from within Google Tag Manager. [M] The Trash can appears there only when it holds at least one item. [M] A trashed tag can be recovered for 30 days before permanent deletion. [M] A deleted tag can be restored if it is still installed on the website; restoring needs the Administrator role, and previous users regain access afterward. [M] Without recovery permission, an Administrator can move the destination from a deleted tag to another tag. [M] A tag or destination deleted more than 30 days ago is no longer attached, and the user sees a "No tag ID" error until it is reconnected. [M]

**Change history.** The History tab at the top of the Google tag page lists changes made when a tag Administrator adds, edits or deletes a setting. Every tag user can view it. You can view changes but not undo them. If the person who made a change was later deleted, the "Published by" column is blank. [M]

Sources: F241, F242, F243, F244, F245, F288, F289, F290, F291, F292, F293, F294, F295, F296, F297, F299, F302, F303, F304, F305, F306, F554, F555, F567

#### Installing the Google tag
Setup needs access to the website code plus either the Google Ads property or the Google Analytics property, depending on where you set it up. [M] You also need the tag ID. [M] The website must be publicly accessible: not in maintenance mode and not behind a password. [M]

Procedure (manual installation with gtag.js):
1. Copy the tag ID from the Tag details section under "Your Google tag". [M]
2. Paste the entire Google tag snippet into the code of every page, immediately after the opening head element. [M] Replace the TAG_ID placeholder with your real ID in `G-`, `AW-` or `DC-` format. [M]
3. Put no more than one Google tag on each page. If a page already has one, add the extra destinations to that tag instead. [M]
4. Configure the Google tag settings; installing the snippet alone does not do that. [M]
5. Verify the installation with Google Tag Assistant (a Google tool, available as a Chrome extension, that confirms the tag is on the site and sending events to Google destinations). If its Summary tab shows relevant events, the tag is set up correctly. [M]

One help page tells the reader to paste the code "between the head tags" and another to paste it at the bottom of the header.php editor in WordPress. [M] Most pages say immediately after the opening head element. The placement wording is not identical across pages; follow the page for your platform. [I]

Sites that already have the Google tag from the previous snippet do not need to retag with the new snippet. [M] Sites using legacy tag types must upgrade to gtag.js or Google Tag Manager. [M] If the tag was already installed from the same Google Ads account, do not add the snippet again; adapt the existing tag and add only the event or phone snippet. [M] Each additional Google Ads or Google Analytics account that the tag must support needs its own config command containing that account's ID. [M]

Sources: F232, F266, F278, F310, F311, F312, F325, F333, F516, F408, F415, F419, F421, F422, F423, F424, F425, F485, F486, F500, F520, F521, F522, F548, F578, F323, F238

#### Website builders and CMS platforms
A **CMS** (content management system) is software such as WordPress that builds and serves a website. Some website builders and CMS platforms have no integrated Google tag support and may not accept every tag ID format; if so, install the tag manually. [M] Some platforms accept a tag ID beginning `G-`. [M] Connecting the Google Analytics web stream is strongly preferred over adding the tag manually, which is the fallback, for example when multiple properties need data. [M]

| Platform | What the help pages say |
|---|---|
| Google Sites | Does not allow custom JavaScript in the page head. [M] |
| WordPress | The site must be public; paste the snippet in the head section of every page. [M] |
| Webflow | Click Publish after changing tag settings; an additional tag ID can be added under Apps & Integrations. [M] |
| Drupal | The Google Tag extension is downloaded separately; the integration is free. [M] |
| Blogger | Free; for a `G-` tag, enter the ID in the Google Analytics Measurement ID box under Basic settings. [M] |
| Duda | Free; enter the ID under SEO and settings, then Google Tools. [M] |
| HubSpot | A Google tag ID can be used; an error message may appear but setup still saves. [M] |
| Typo3 | Enter the tag ID in the search field of the service setup. [M] |
| Shopify (new checkout) | The new checkout limits third-party tag managers; tags installed through checkout.liquid or Additional Scripts and not migrated break measurement. [M] |

Sources: F277, F278, F308, F309, F313, F314, F335, F336, F389, F390, F393, F394, F395, F396, F397, F398, F407, F432, F433, F434, F609

#### Google tag versus event snippet
The Google tag goes on every page. An **event snippet** is a second piece of code that goes only on the pages where a specific action occurs, such as a purchase thank-you page, and it reports that action as a conversion. [M] The event snippet can go anywhere in the page code but only after the Google tag snippet. [M] If the tag is already installed, only the event snippet needs adding. [M] Dynamic remarketing ads need both. [M]

For a click conversion, such as a tap on a phone link, the click event snippet goes in the page head directly after the Google tag, and the site must call `gtag_report_conversion` on click with the link or phone URL as the parameter. [M] For Call From Website conversions, the tag must be on every page where the tracked phone number is displayed, and the phone snippet goes before the config command. [M]

The Google tag method records a conversion when a visitor reaches a conversion page, such as a thank-you page after purchase. [M] Use the correct conversion ID and label in the event snippet. [M] The same advice applies if you use Google Tag Manager. [M] After setting up a conversion, verify the tag installation. [M]

Sources: F316, F502, F503, F504, F505, F506, F507, F509, F519, F523, F524, F676

#### The config command and standard initialization
In the older gtag.js code, `gtag('config', 'ID')` is a line of page code that starts the tag for an ID and applies its settings. [I] The help pages now say the `gtag('config')` command is deprecated and not supported with `gtm.js` snippets. [M] Event commands should come after the config command; the diagnostic "Config command out of order" appears when event commands are sent first, and the fix is to place the config command before any event commands on every page. [M]

The changed default concerns Tag Manager containers that were migrated from the Google tag (gtag.js) experience. Under **standard initialization**, the Initialization trigger fires as soon as the container loads and all configuration is kept in the Tag Manager interface. Under the **legacy** behaviour, the container waits for an in-page `gtag('config')` command before the Initialization trigger fires. [M] Google describes standard initialization as faster and more reliable. [M] Which behaviour applies is controlled by a checkbox, "Support gtag('config') initialization", which appears only on web containers migrated from the Google tag experience to Tag Manager. [M]

| Container type | Checkbox shown? | Initialization trigger behaviour |
|---|---|---|
| Standard `GTM-` container never a Google tag container | No | Ignores in-page config commands; needs no change. [M] |
| `/gtm.js` container | Not affected | Initializes on container load (right after Consent Initialization) and ignores on-page config commands. [M] |
| `/gtag/js` container, box checked | Yes | Waits until an in-page config command runs for an allowed container ID. [M] |
| `/gtag/js` container, box unchecked | Yes | Fires on container load without waiting for config. [M] |

[M] With the box checked, destination tags wait for a config command whose ID is on the Allowed Container IDs list; if that command is later removed from the site, destination tags will not fire. An ID added under Additional container IDs makes the tag fire on config commands for that ID and merges their settings in. [M] Existing installations stay fully supported, and migrated containers keep working with the box checked and no site changes. [M]

To move to standard initialization safely:
1. Copy all in-page `gtag('config')` parameters into the Google Tag or Destination Tag settings in the Tag Manager interface. If the same parameter is set in both places, the interface value wins. [M]
2. Uncheck the box and publish. The checkbox is set per Initialization trigger, so one trigger can keep legacy support while another uses standard initialization. [M]
3. In Tag Assistant, confirm the tag fires on Initialization, all expected parameters are present, and exactly one page view is sent per page. [M]

Expect three side effects: parameters from in-page config commands stop being applied when the Initialization trigger fires; events that used to wait for the config command are sent earlier; and the destination tag sends its automatic page view at initialization, which can duplicate page views from other sources. [M] Stale config commands can stay on the page but have no effect for that container. [M] To roll back, re-check the box, confirm all IDs are on the Allowed Container IDs list, and publish again. [M]

A related sending detail: adding a destination tag automatically sends a page view for that destination. [M] To stop the tag adding visitors to remarketing lists on initial page load, add `send_page_view` set to `false` in the configuration settings. [M]

Common mistake: pages that use a GTM snippet and rely on `gtag('config')` must update to the gtag.js snippet, and using a `G-`, `AW-` or `DC-` ID through the `gtm.js` path is unsupported. [M] Either remove the `gtm.js` snippet and any standalone config commands tied to it, or, when GTM manages other tags, keep the GTM snippet and replace the `G-`, `AW-` or `DC-` IDs with your `GTM-` ID. [M] A correct result in Chrome DevTools shows requests going to `googletagmanager.com/gtag/js`, not `/gtm.js`. [M] Unsupported implementations may cause unexpected changes to tag behaviour. [M]

Sources: F324, F376, F377, F484, F490, F491, F492, F493, F494, F495, F496, F566, F575, F649, F650, F651, F652, F653, F654, F656, F657, F658, F659, F660, F661, F662, F663, F664, F665, F666, F667, F668, F669, F670

#### Consent, privacy and the tag
Details of consent mode are in section 2.13; here is what bears on the tag. Website visitors must be asked for consent so the tag can write and read cookies. [M] The advertiser is responsible for understanding applicable laws and for obtaining consent on its website or app and for any data it uploads. [M] Google recommends collecting consent through a Consent Management Platform (CMP, a banner tool that records visitor choices) or the CMS, then sending it to Google. [M] With a CMP, the banner must load before the tag sends any data, and the default consent state must be set before any tag or code uses or updates consent. [M] Several CMP pages stress pasting the default consent code and the CMP script at the very top of the head. [M]

Data transmission controls are in Google tag settings for Google Ads, Google Analytics and Campaign Manager 360, and in Tag Manager settings for directly connected destinations. [M] "Don't transmit any advertising data" blocks advertising data unless consent is granted; "Prevent all consent diagnostics data transmission" blocks tag and consent mode data until consent is granted. [M] The ads cookie feature can be switched off at any time by turning off form interactions in the tag settings under the tools icon. [M]

Because the tag sends the page URL, personal data in URLs matters: email or other PII (personally identifiable information, data that identifies a person) in custom campaign parameters can pass PII to Google. [M] If that happens the advertiser gets a breach notice and its data segments are disabled until fixed. [M] Section 2.14 covers this in full.

Sources: F286, F287, F301, F327, F342, F353, F354, F363, F370, F435, F436, F437, F510, F511, F514

#### Common mistakes with the Google tag
- Two Google tags, or a Google tag plus a Tag Manager container, on the same page. [M]
- Pasting the snippet again when a tag from the same Google Ads account is already installed. [M]
- Leaving pages untagged; each untagged page is a gap in measurement. [M]
- Combining two tags with differing configurations and expecting both configs to run. [M]
- Having a single administrator on the tag. [M]
- Unchecking the config checkbox without first copying in-page parameters. [M]
- Sending redirect traffic without keeping the `gad_*` parameter; the tag expects it on the page where tags load. [M]

Sources: F245, F264, F290, F311, F494, F520, F624, F679

### 2.3 Google Tag Manager

#### Containers, tags, triggers and variables in plain words
**Google Tag Manager** (GTM) is a tool for managing tags through a web interface instead of editing page code each time. [I] Its building blocks:

- A [**container**](14-glossary.md#container) is the package of tags, triggers and variables that you install on the website once. One container can load all your tags, with settings and permissions set at container level. [M] Container settings are managed in one place on the Settings tab. [M]
- A **tag** here is one task, for example "send this conversion to Google Ads". [I]
- A [**trigger**](14-glossary.md#trigger) is the rule that says when a tag fires, such as "on every page" or "when the order-confirmation page loads". [I]
- A **variable** is a named value that tags and triggers can read, such as an order value or an email field. [I] The pages mention, for example, new customer variables that must be added on the checkout page before Tag Manager can reference them. [M]
- The **data layer** is a place on the page where the website hands values and events to Tag Manager. Pushing a custom event such as `purchase` to the data layer is a best practice for Tag Manager setups. [M]

A change to the Google tag or to container settings affects all associated destinations. [M] Containers that hold Google Ads and Floodlight tags load a Google tag automatically before sending events. [M] Websites using only the Google tag can now use interface-driven tagging, debugging and version control, because gtag.js gained Tag Manager capabilities. [M]

Sources: F237, F265, F549, F552, F559, F560, F672, F673

#### Reusing configuration and the Google tag inside Tag Manager
Because one Google tag can serve many destinations, you create the Google tag once in the container and give it a tag ID. In Tag Manager the ID is entered in the Tag ID field when you create a Google tag. [M] By default the TAG_ID in the snippet is a `GTM-` ID; to get an Ads-specific measurement ID (`AW-`) instead, generate it from the Container IDs section of the container settings in the Admin page. [M] Google Tag Manager shows Google tag IDs only if you manage a Google Ads, Analytics or Google tag in a container, and viewing them needs access to the account tied to that tag. [M]

To make the Google tag fire before your other tags, give it the **Initialization - All pages** trigger under Triggering. [M] Google recommends sending data directly to Google destinations and setting initialization behaviour with the Initialization trigger. [M] The Initialization trigger and the older config-command behaviour are explained in section 2.2 (the config command and standard initialization); in short, standard containers ignore in-page config commands. [M] When the same parameter is set in the Tag Manager interface and in an in-page config command, the interface value wins. [M]

For consent, a **Consent Initialization** trigger always fires before all other tags, including Initialization triggers. [M] Each web container includes a "Consent Initialization - All Pages" trigger by default. [M] Tags that do not manage consent should use an Initialization trigger, not the Consent Initialization trigger. [M]

Two further routes are mentioned. To send data to non-Google services using only Tag Manager, a site that already has a Google tag must update the ID linked to its container. [M] For server-side sending, the `server_container_url` configuration parameter is set to the Tag Manager server container URL. [M]

Sources: F227, F228, F426, F427, F428, F490, F543, F568, F573, F574, F611, F612, F619

#### Setting up conversion tracking through Tag Manager
The website sends the conversion to Google through the tag, and the conversion action in Google Ads must match the tag's settings. [I] Steps based on the help pages:
1. Install the Tag Manager container on every page; if the Google tag is configured in Tag Manager, it must be linked to the correct Google Ads account. [M]
2. Create or reuse the Google tag in the container with its Tag ID, fired on the Initialization - All pages trigger. [M]
3. Add the conversion tag using the correct conversion ID and label from the Google Ads conversion action. [M] Fire it on the trigger that matches the conversion, for example a purchase event pushed to the data layer. [I]
4. If the container has a Google tag on each page, make sure the conversion linker is present. [M] A diagnostic called "Missing conversion linker" appears when a Floodlight or Google Ads tag exists but no conversion linker tag is in the container. [M] When using Tag Manager, confirm the conversion linker is set up correctly. [M]
5. Test with **Preview** (the Preview button in the top right corner) before publishing; Tag Manager changes take effect only after the container is published. [M]
6. Confirm with Google Tag Assistant that the conversion fires on the conversion page. [M]

If you use the Google tag directly and Tag Manager together, consolidating to one method, preferably Tag Manager, avoids tracking problems. [M] Do not install multiple Google tags or Tag Manager containers on the same page. [M] Do not send the same conversion event more than once; use a unique identifier such as an order ID to deduplicate (section 2.6). [M]

Where the setup meets other features: enhanced conversions at account level offer three collection methods, Google tag, Google Tag Manager or the Google Ads API. [M] For enhanced conversions for leads, after turning it on in Goals settings you choose Google tag or Tag Manager to match how the site is tagged. [M] The Enhanced Conversions assistant (EC Assist) needs access to the linked Tag Manager account if your tag runs through Tag Manager. [M] An additional offline data source can only be connected to website conversions set up manually with code through the Google tag or Tag Manager. [M] A technical support appointment for the tag takes about 30 to 60 minutes, and if Tag Manager manages the tags someone with admin access to that account must attend. [M]

Sources: F403, F426, F427, F565, F570, F576, F583, F591, F593, F594, F605, F610, F614, F625, F640, F641, F647, F676, F677, F678, F679, F445

#### Consent settings in Tag Manager
Tag Manager can stop tags that are not consent-aware from firing until the required consent is granted, and tags without built-in consent checks can get them through Advanced > Consent Settings in the tag configuration. [M] Many CMP banners also have a setting that blocks Google tags until consent is given. [M]

The default consent state is set in a consent tag. Set its trigger to Consent Initialization - All Pages. [M] Set the default of each consent parameter, and Google recommends "denied". [M] Defaults can be set globally or by region: leave the region field blank for a global row, and put comma-separated ISO 3166-2 codes (standard codes for countries and sub-regions) in region rows. [M]

The Consent Overview page is turned on under Admin > Container Settings, then Additional Settings, "Enable consent overview". Bulk changes made there take effect only after the container is published. [M] Tag Manager's consent configuration currently supports TCF (Transparency and Consent Framework) Purpose 1 only. [M]

A Google tag is blocked in Tag Manager if a consent-based trigger or variable is among its trigger conditions, and blocked in Tag Assistant if it shows a "Required Additional Consent" section with one or more rows. [M] To undo manual CMP blocking, restore the original Google tag as downloaded from the Google platform. [M] Exception triggers should be removed only from the listed Google tags, not from non-Google tags. [M] Tag Manager data transmission settings apply only to Google destinations directly connected to the container, and for server-side Tag Manager, redaction is set in the server container. [M]

Sources: F317, F318, F319, F366, F542, F544, F545, F546, F547, F569, F571, F581, F589, F590, F608, F616, F617, F618, F629, F632, F633, F636, F639

#### Container hygiene
- **Publish deliberately.** Changes take effect only on publish, so preview first. [M]
- **Keep one container per page** and one Google tag per page. [M]
- **Do not mix snippets.** Do not use a GTM snippet container with `gtag('config')` commands for non-GTM tag IDs. [M] Remove stale gtm.js and config commands as in section 2.2. [M]
- **Check initialization behaviour** after any migration: for migrated containers, decide on the checkbox and verify in Tag Assistant. [M]
- **Mind placement.** Where tags sit on the page affects how quickly they load and activate. [M]
- **Use official integrations** where they exist: for WooCommerce use the official Google for WooCommerce integration rather than custom Tag Manager scripts to capture checkout conversions. [M] For Shopify, the new checkout limits third-party tag managers. [M]
- **Trash and recovery.** Deleted Google tags go to Trash for 30 days (see section 2.2). [M]
- **If Tag Assistant says "Could not connect"**, the tag or container may be blocked from loading. [M] A conversion tag in an iframe can show the page as unknown, and the noscript part of a conversion snippet cannot read the page location. [M]
- **Redirects.** Keep the `gad_*` parameter, because tags expect it on the page where they load. [M]
- **Permissions for setup.** The tag gateway setup requires publish permissions on the relevant containers. [M]

Sources: F241, F433, F570, F572, F582, F591, F597, F606, F607, F624, F642, F651, F652, F679

### 2.4 Google tag gateway

#### What the gateway is and why it exists
Normally the Google tag (the snippet of code that sends measurement data from a visitor's browser to Google) sends its requests straight to Google's servers. Those servers sit on a domain that is not your website's domain, so the request is a **third-party** request. Browsers and ad blockers restrict third-party requests more than requests to the site the visitor is already on. [I]

The [**Google tag gateway**](14-glossary.md#google-tag-gateway) changes the route. The browser sends the measurement request to your own domain (a **first-party** domain), and your own infrastructure forwards it to Google. Google's help pages describe this as routing measurement data through your own website server to improve its accuracy, and as routing it through your first-party infrastructure. [M] The infrastructure in the middle is usually a [**content delivery network (CDN)**](14-glossary.md#content-delivery-network-cdn): a network of servers that sits in front of your website and delivers pages from servers close to each visitor. Examples named in the help pages are Cloudflare, Akamai and Fastly. [M]

Why Google recommends it: Safari and Firefox do not allow conversion measurement with third-party cookies, so conversions on those browsers are modeled (estimated statistically rather than observed). Safari also limits how long first-party cookies may live, and conversion modeling applies to latent conversions (conversions that happen after that window ended). [M] A help page on tag diagnostics says that if you route less than about 75% to 80% of your web conversion traffic through a first-party domain or CDN, your tags stay exposed to browser and ad-blocker restrictions. [M] It also tells advertisers to load all tags from the first-party domain through the gateway to avoid missing conversions. [M]

Worked example [I]: a shop records 10,000 conversion-related tag requests in a month. If its gateway covers only the main domain and 7,000 requests go through it, that is 7,000 / 10,000 = 70%, below the 75% to 80% range. The other 3,000 requests still go to Google directly and remain exposed to browser and ad-blocker restrictions.

In a May 2025 announcement (dated 2025-05-02), Google reported that advertisers who set up the gateway saw an 11% uplift in signals. [M] The page does not say how the uplift was measured or compared (see "What is not known").

Sources: F685, F686, F694, F730, F712, F769, F772, F816

#### Where it is available and what it needs
- **Products:** the gateway is available in Google Analytics, Google Ads and Search Ads 360. [M]
- **A working Google tag first.** The Google tag must already be running on your website before you set up the gateway. [M]
- **Admin access to both sides.** You need admin access to both your Google tag and your CDN. [M] If you use a CDN-based route, you must use a CDN such as Akamai, Cloudflare or Fastly and hold its login credentials. If you do not use a CDN and do not have its login credentials, you cannot adopt the gateway through that route. [M]
- **No custom code implementations.** The gateway for advertisers is not currently compatible with custom code implementations. [M]
- **More than one domain.** If your tag runs on several domains, adopt the gateway on the other domains too. [M]

Google's setup guidance branches by where your site is hosted: if you use server-side Google Tag Manager (a tag container that runs on a server you control instead of in the visitor's browser), enable the gateway inside your server container; if the site is hosted on Google Cloud behind Google Cloud Load Balancer, enable it in Google Cloud settings; if the site is built and hosted on Webflow, use the Webflow instructions; otherwise use the CDN route. [M]

Sources: F709, F711, F751, F773, F778, F813, F814, F815, F816, F817

#### Setting up with Cloudflare
1. Confirm the Google tag is already on the site. [M]
2. In Google Tag Manager, start the gateway setup and integrate your Cloudflare account. This requires signing in to Cloudflare and granting Google permissions. [M]
3. The Cloudflare user needs the account role Super Administrator, Administrator or Zaraz Admin. With domain-scoped roles, the domain role must be Domain Administrator. [M]
4. Leave the **Automated** option selected (it is the default when you set up through a CDN) unless you want manual control. [M] With Automated, the gateway can add the missing Google tag automatically to domains that have none, if you choose those untagged domains. [M]
5. Deploying with Cloudflare Snippets through Tag Assistant (Google's tag-checking tool) requires a Cloudflare Pro plan or higher. [M]
6. If setup keeps failing with an error, set it up from the Cloudflare interface instead of Google Tag Manager. If Cloudflare is undetected or incompatible, set up the gateway manually (self service). [M]
7. If you skip manual re-tagging where it is needed, browsers keep requesting scripts directly from Google and bypass the gateway. [M]

Google describes Cloudflare as a one-click integration, with Fastly and Google Cloud CDN named as further planned partners in the May 2025 announcement (dated 2025-05-02). [M]

A related diagnostic: the **tag data restricted** recommendation appears when a supported CDN such as Cloudflare is in use but the gateway for advertisers is not enabled. [M]

Sources: F732, F751, F752, F753, F756, F757, F758, F760, F761, F762, F763, F764, F765, F766, F767, F771, F774

#### Setting up with Akamai
1. You need administrative permissions on your Akamai account to authorize the connection. [M]
2. During Akamai sign-in a pop-up asks you to Deny or Authorize Google Tag Manager access. You must choose Authorize. [M]
3. The in-product Akamai integration can set up the gateway scripts for you automatically. [M]

Limits and costs stated on Google's Akamai page:

| Topic | What the page says |
|---|---|
| Tag configurations | The gateway supports only one Google tag configuration on Akamai. Configuring several tags directly on Akamai can make the gateway malfunction and create a script-injection risk. [M] |
| Several containers | You can use the integration with Script Injection disabled. [M] |
| Several measurement paths | Meant for cases such as separate security perimeters, business units or multi-domain setups that need segregated traffic. [M] |
| Feature fee | Akamai's native Property Manager behavior has a $0 USD feature fee, as stated on this Google page. [M] |
| Traffic charges | The extra first-party tag requests and bandwidth still count toward your contracted Akamai plan ceiling. If total traffic exceeds your contracted tier limits, standard metered overage rates apply. [M] |
| Bypassing the template | Custom redirects, EdgeWorkers or nested paths can incur extra Akamai charges beyond the $0 USD feature integration. [M] |
| Compression | Without compression, gateway scripts can grow from about 150 KB to about 600 KB per page load. [M] |
| Bot traffic | Large retail catalogs routing tags through a first-party path may expose price-scraper bots. Filter bot traffic with Akamai WAF (web application firewall) or Bot Manager to prevent artificial bandwidth spikes. [M] |

Worked example of the compression point [I]: a site with 100,000 page loads per month sends 100,000 × 150 KB = 15,000,000 KB, about 15 GB, of gateway scripts through its CDN with compression. Without compression it is 100,000 × 600 KB = 60,000,000 KB, about 60 GB, four times as much, all of which counts toward the Akamai plan ceiling.

Sources: F777, F779, F780, F781, F782, F783, F784, F785, F786, F787, F788, F789, F790, F791

#### Other documented routes: Fastly, Google Cloud, Webflow, Duda
- **Fastly** (beta as of December 2026): supports only one Google tag configuration; configuring several tags directly on Fastly may break the gateway and may expose it to script injection. If the gateway is already set up for another URL you may need to choose Add CDN. Choosing untagged domains makes the gateway add the missing tag. If Fastly is undetected or incompatible, use self service. A successful setup shows an Active status beside each domain. [M]
- **Google Cloud:** the integration itself is free; you pay only standard Google Cloud Load Balancer usage. You need a Google Cloud project that contains the domains you want to run through the gateway, and the Google Tag Gateway Admin role in that project. The classic Application Load Balancer is not supported; you must migrate to the Global External Application Load Balancer. [M]
- **Webflow:** republish the site after setting the Google tag ID to enable the gateway. The gateway is enabled for all tag deployments made by following the Webflow steps, and measurement data is routed through your first-party infrastructure on your Webflow domain. Self-hosted Webflow exports do not get the gateway natively from Webflow at this time. [M]
- **Duda:** once the tag ID is set up, no further action is needed to enable the gateway. [M]

Sources: F707, F710, F712, F713, F736, F798, F799, F800, F801, F802, F804, F805, F806, F807, F808, F809, F810, F811, F812

#### Checking that it works
A domain shows one of these statuses on the gateway setup screen:

| Status | Meaning |
|---|---|
| Not started | The gateway has not been activated for the domain yet. [M] |
| Pending | The gateway is enabled but no diagnostic information has been received yet. [M] |
| Active | A successful setup. In Google Tag Manager, look for a green Active label in the gateway Admin setting. [M] |

To confirm that hits really take the new route, open Tag Assistant, go to Summary, then Output, then Hits Sent. It shows whether hits are routed to your measurement path. [M] Deleting the gateway configuration turns the feature off for all active domains. [M]

Sources: F708, F754, F755, F759, F807, F885, F886

#### Privacy and data handling
- **Encryption.** When Google Ads tags are used with the gateway, data (including enhanced conversions data) is encrypted before it is sent. [M] [**Enhanced conversions**](14-glossary.md#enhanced-conversions) add hashed first-party customer data (details are in section 2.7) to existing conversion data. [M] This encryption, used with server-side Google Tag Manager or the gateway, is currently available only for Google Ads tags. [M]
- **Trusted execution environment (TEE).** A TEE is a protected processing area on a server in which data can be handled without the server's operator being able to read it. [I] Google's help pages say a TEE is turned on automatically, with no opt-out, for advertisers who use Google Ads as a destination, and that gateway users are eligible to use one. [M] They add that encryption applies to gateway users who have conversion-based customer lists. [M] Client-side tagging advertisers should not see a bill increase, because encryption happens in the browser. [M] Two pages (the May 2025 announcement and the Google Cloud page) say gateway tags will "soon" get confidential computing by default. [M]
- **IP address.** With the gateway, Google sees the CDN's IP address, not the visitor's original one. With integration-based setups, the geolocation header configuration is typically automatic. [M]
- **EEA.** Google Ads conversion hits still route through the gateway even for users in the European Economic Area. [M]
- **Cookies.** The gateway processes only the Google first-party cookies needed for measurement and functionality, and drops any non-Google first-party cookies forwarded through it. [M]

Sources: F687, F689, F690, F719, F737, F741, F748, F770, F792, F795, F796, F797, F803, F820, F821, F822, F823, F824

### 2.5 Tag diagnostics and coverage

#### Where the diagnostics live
Google Ads checks your tagging in several places, each with a different job.

| Tool | What it shows | Where |
|---|---|---|
| Tag diagnostics (Tag quality, Diagnostics tab) | Real-time monitoring of tag activity across the top domain and subdomains where the Google tag or a Google Tag Manager (GTM) snippet is installed. [M] | Goals > Conversions > Summary, Diagnostics tab. [M] |
| Tag coverage summary | A list of pages and whether each is tagged. [M] | Inside Tag diagnostics. |
| Enhanced conversions diagnostics | Account-level view of enhanced conversions status, match status and alerts. [M] | Diagnostics tab at the top of the Summary page in the Goals menu. [M] |
| Offline conversion diagnostics | Problems with imported offline data. [M] | Conversion summary page of the account. [M] |
| Tag Assistant | Real-time check of one page: use it to verify the tag implementation and debug. [M] | Start it, then visit the page. [M] |

Sources: F861, F862, F870, F882, F888, F896

#### Reading the numbers: timing, thresholds, volume
- **Delay.** After tag corrections or after data is received, the status can take up to 48 hours to update. [M]
- **Window.** Diagnostic report alerts use the past one day of data; if that day has too little data, the past 7 days are used. [M]
- **Minimum volume.** Alerts are not displayed when there are fewer than 20 conversions in the past 7 days, because the volume is too low to judge. [M] Example [I]: an account with 14 conversions in the past 7 days sees no alerts even if its tag is broken, so a silent screen is not proof that tracking is healthy. Google also notes that with very low traffic or few conversions, tracking alerts can be false positives. [M]
- **Coverage rate.** It defaults to the last 7 days and can be switched to the last 30 days. [M]
- **Match status.** Best practice is to send as many match keys (email, address, phone number) as possible to improve match status. [M] (Match keys are explained in sections 2.7 and 2.8.)
- **Real-time versus traffic-based status.** Tag status needs enough traffic volume to show that a page is tagged. To see a real-time status for one page, start Tag Assistant and visit it. [M]

Sources: F848, F849, F850, F851, F852, F853, F854, F855, F856, F860, F861, F879, F881, F895, F898

#### The Tag coverage summary
1. **Capacity.** The summary can include up to 10,000 pages. [M]
2. **Automatic removal.** Pages with no tagging signals for 60 days are removed automatically. [M]
3. **New pages.** Pages you add may take up to 24 hours to update their status if you rely only on live traffic. [M]
4. **Adding URLs.** Enter them one per line and click Add. Uploading a CSV with the Overwrite option replaces all URLs in the summary with the contents of the file. [M]
5. **Filtering.** The Filter options are Show all, Included, Suggestions, Added by you, and Ignored. [M]
6. **Other tags.** Pages where other tags are found are listed too. [M]
7. **Ignoring a page.** Hover over its row and click Ignore on the right. Ignored pages do not appear in the Tag diagnostics tool. [M]
8. **A test site** can be included in the log scan by tagging it with the same Google Ads customer ID used for personalized advertising. [M]

Sources: F857, F858, F859, F863, F864, F865, F866, F867, F868, F893

#### Common alerts and what Google says to do
| What you see | What it means | What Google's pages say to do |
|---|---|---|
| Google tag is missing transaction ID | The tag is sending data but its transaction ID is missing or invalid. [M] | Pass your own advertiser-assigned transaction IDs; the temporary IDs Google generates (starting GG_) cannot clear the alert. [M] See 2.6. |
| Tag data restricted | A supported CDN such as Cloudflare is used without the gateway for advertisers enabled. [M] | Enable the gateway and load all tags through your first-party domain. [M] |
| Redirects losing click data | A redirect strips the click identifier ([**GCLID**](14-glossary.md#gclid), Google click ID) from the landing URL. [M] | Fix server-side redirect code so it passes a GCLID; website or server-side redirects must not strip the GCLID parameter. [M] |
| Tag found too low on page (critical issue) | The tag is installed too low in the page code. [M] | The name implies moving it higher in the page. [I] |
| Event sent without its destination tag | An event is sent to a Google product without first firing the matching destination tag or Google tag. [M] Tag Assistant and Tag Diagnostics both warn. [M] | Make the Google tag or destination tag fire first. [I] |
| No relevant events on the Summary tab | The tag may not be connected to the destination. [M] | Check the connection between the tag and its destination. [M] |
| em parameter shows tv.1 and is empty | Enhanced conversions coverage is missing or the setup is wrong. [M] | Review the enhanced conversions setup (section 2.8). [M] |

Sources: F731, F732, F730, F841, F869, F878, F880, F883, F943, F945, F1031

#### Dismissing and recovering alerts
- You choose which domains you receive alerts for; you can stop monitoring irrelevant domains and re-enable them later. [M]
- Some alerts cannot be dismissed. [M]
- Dismissed issues no longer affect the overall tag quality. Dismissed items stay visible for 90 days until the issues are no longer detected. [M]
- To recover a dismissed alert, open the Diagnostics tab, scroll to the dismissed items at the bottom of Tag quality, and click Recover from the 3-dot menu. [M]
- Some diagnostics and recommendations roll out gradually and may not yet appear in an account. [M]

Sources: F872, F873, F874, F875, F876, F877

#### Basics that diagnostics assume
- **Auto-tagging** attaches the GCLID parameter to the URL customers click, which identifies the ad clicked for each visit. It must be on for accurate conversion measurement and must stay on at all times. [M]
- **Tag type.** Use the full JavaScript sitewide tag rather than a pixel-only image tag, which may affect tracking in some browsers; the JavaScript version is recommended because it leads to fewer implementation errors. [M]
- **Where to get snippets.** Sitewide conversion tag snippets can only be obtained from Google Ads. [M]
- **Phone snippet.** It must be added to every page where the tracked phone number appears. [M]

Sources: F889, F892, F894, F897, F899, F900, F901, F1048

### 2.6 Counting, values and duplicates

#### The Count setting: Every or One
Each [**conversion action**](14-glossary.md#conversion-action) has a Count setting. Several conversions of the same type for one ad click are recorded separately only if they have different times and the setting is **Every**. [M] With **One**, only one conversion is counted per ad click, even when several purchases result from that click. [M]

Worked example [I]: a customer clicks one ad and buys three times in a week at $50 each. With Every, Google Ads shows 3 conversions and $150 of conversion value. With One, it shows 1 conversion and $50.

Google's guidance is that adding a transaction ID, not changing the Count setting, is the recommended way to avoid double-counting purchases. [M] When you use BRAIDs (the privacy-safe click identifiers for iOS traffic, see section 2.10), the conversion count setting must be Every; otherwise the upload may fail with an error. [M]

Sources: F953, F962, F963, F1026, F1027

#### Transaction IDs: preventing double counts
A [**transaction ID**](14-glossary.md#transaction-id) (also called an order ID) is a unique label for one purchase or lead, such as the order number. Google Ads uses it to recognise that two reports describe the same event. If two conversions for the same conversion action share a transaction ID, Google Ads treats the second as a duplicate and does not count it. It may process only the first instance. [M]

Worked double-count example [I]: a customer places order 10432 for $80 after clicking an ad. The thank-you page loads, then the customer refreshes it, so the tag fires twice. Count is Every.
- *Without a transaction ID:* two hits at different times, so 2 conversions and $160 recorded for an $80 sale.
- *With transaction_id = 10432 on both hits:* the second hit is a duplicate of the first, so 1 conversion and $80.

The same mechanism lets the tag and an uploaded data source describe one event instead of two: offline uploads and tag events with the same transaction ID are recognised as one event. [M] A third double count comes from double tagging: when a third-party CMS plugin manages tags, make sure the site is not double-tagged, because that causes duplicate reporting. [M] When two Google tags are combined, the ignore-duplicate on-page configuration option is turned on automatically. [M]

**Rules for a good transaction ID**

| Rule | Detail |
|---|---|
| Unique per transaction | Generated dynamically by the website backend or e-commerce platform for each purchase. [M] |
| Allowed characters and length | Numbers, letters, dashes and spaces, up to 64 characters. [M] |
| No personal data | It must not contain information that could identify individual customers. Email addresses, URLs, domain names and custom domains must not be used. [M] |
| Not generic or static | Values such as button-confirm, congrats, thank_you, not set, buy, Page View, 1234 and Google must not be used. Hardcoding the same ID or failing to keep IDs unique leads to significant undercounting. [M] |
| If it is in a URL | When the ID sits after a question mark as key=value, only the value is the transaction ID. [M] |

**Where it appears in setup.** With the Google tag event snippet, add a transaction_id parameter that uses the variable holding the unique ID. [M] In Google Tag Manager the ID must be entered as a variable, not a static string; the Data Layer Variable Name field gets transaction_id, and the name must exactly match the key in the dataLayer.push() code. [M] Code-based setup is required for transaction IDs, button clicks and dynamic values. [M] In Chrome Developer Tools, the parameter in the Google Ads conversion request is typically named oid; in a test purchase it should not be a static value or appear as undefined. [M]

**What GG_ means.** An ID starting with GG_ is a temporary Google-generated ID, added automatically only when the tag does not send its own. It means your page is not assigning an ID, so treat it as blank; it cannot be used for conversion adjustments and cannot clear the "missing transaction ID" diagnostic. [M]

**Invalid IDs.** Problems include duplicates, invalid characters, IDs that are too short or too long, and email addresses used as IDs. The fix is to make each ID unique and correctly formatted. [M] Placeholder values such as undefined or order_id being passed are a common error, and server-side variables that do not resolve (for example {{ order_number }} appearing literally) cause errors. [M] Sending transaction_id on every Google tag ping avoids low overlap with uploaded data. [M]

**Limits to know.** Transaction IDs are not shown in Google Ads reports. Adding one does not remove duplicate view-through conversions (conversions after seeing but not clicking an ad). [M] When importing from ad clicks, a unique ID (or order ID) can optionally be added in its own column; IDs can track both online and offline conversions. [M] Alert conversion counts deduplicate by order ID, so multiple Ads API pings with the same order ID count as one. [M] External attribution is not compatible with order IDs for deduplication or adjustments. [M]

Sources: F914, F923, F933, F953, F986, F995, F1007, F1008, F1009, F1010, F1011, F1012, F1013, F1014, F1015, F1016, F1017, F1019, F1022, F1023, F1024, F1025, F1028, F1029, F1030, F1031, F1033, F1034, F1035, F1038, F944, F945, F973, F974, F837, F985

#### Matching tag events to uploaded data
When you add a second data source to supplement website conversions, a transaction ID is required. [M] Within one conversion action Google matches additional-source events to tag events by transaction_id. [M] A supported coded website conversion must actively pass a transaction ID to be used with an additional source. [M]

1. The ID from the added source must exactly match the one captured by the tag. Prefixes, suffixes or extra spaces stop deduplication and accurate reporting. [M]
2. Your system must reliably generate, capture and send the same ID for both the tag and the offline data. [M]
3. Each upload needs a transaction ID and conversion date and time, plus at least one attribution identifier such as hashed user data or a click ID. [M]
4. A tag without a transaction ID triggers a diagnostic alert because website events cannot be matched to the server-side upload. [M]
5. For side-by-side comparisons, allow a 28-day warm-up period and use the All conv. (by conv. time) metric. [M] During a trial of a new offline source, its data is used only for reporting and diagnostics. [M]

What happens on a match: a matched offline upload with a new value updates the existing conversion instead of creating a new one. [M] The uploaded value permanently overwrites the value the tag recorded. [M] Updated values for transactions already recorded by the tag are processed only for conversions up to 55 days old. [M]

Worked example [I]: the tag recorded order 5521 at $80. After a discount the system uploads order 5521 at $72. Google Ads then shows one conversion worth $72 (not two conversions, $152). If the upload is made 60 days after the original conversion, the page says the update is not processed.

Plain duplicate uploads are handled too: the same conversion is imported only once; a conversion with the same GCLID, conversion name and time as one already received is deduplicated; re-uploading earlier events does not double count; duplicates are not counted and an error message identifies them. [M]

Sources: F818, F819, F887, F909, F952, F954, F976, F982, F983, F993, F994, F995, F996, F997, F1018, F1020, F1021, F1036, F975

#### Conversion values
A conversion value is the money (or other worth) assigned to a conversion so bidding can optimize on it. Google's pages say to implement at least one value measurement option based on business objectives. [M]

| Option | How it works |
|---|---|
| Same value for every conversion | Available for some conversion actions. If you sell only one item at one price, enter that price instead of the default value of 1. [M] |
| Different values per conversion | The tag must be edited to track transaction-specific values. [M] Dynamic values can be captured only if the value is on the page where the tag fires. [M] |
| Default value as fallback | If the tag or an added source supplies no value, the default conversion value applies. [M] A blank value in an offline upload also uses the default set when the action was created. [M] |
| Conversion value rules | Adjust values by specific rules so bidding optimizes in real time to those values. [M] The Multiply adjustment accepts a multiplier from 0.5 to 10; the Add adjustment must be a positive amount greater than 0. [M] |
| Conversion value calculator | For lead measurement, estimates the average value of conversion actions for value-based bidding. [M] |

You can change the value of an existing conversion action as often as you like; a change applies only to later conversions and usually takes effect within a few hours. [M] Setting up methods: the URL method tracks a page load when no transaction-specific values are needed; the code method measures clicks or adds value tracking, transaction IDs or custom parameters. [M] Optional settings (value, count, windows, attribution) are under Conversion settings. [M]

Bidding rules tied to values:
- Campaigns using Maximize conversion value or Target ROAS (target return on ad spend, conversion value divided by cost) must send a conversion value for accurate measurement and bidding. [M] To use Target CPA, Target ROAS or Maximize conversion value with offline conversions, upload all conversions and assign values. [M]
- Conversions with a 0 value are generally not recommended for value-based bidding; do not upload 0-value conversions and restate later unless you use conversion adjustments. [M]
- When adopting Target ROAS, include the new values in the Conversions column and wait 6 weeks for the campaign to receive values at a similar rate. [M] Allow a ramp-up of at least 2 weeks or 3 conversion cycles before judging value-based bidding. [M] Feed values back consistently, aiming for daily uploads. [M]
- Avoid extra constraints such as CPC limits with value-based bidding; they can hinder results. [M]

**Upload format mistakes.** Apart from 0 for a full refund, every uploaded value must be numeric, greater than 0 and correctly formatted. [M] Units are not converted automatically: uploading integer cents causes severe value inflation. [M] Worked example [I]: an order of $72.50 sent as 7250 is recorded as 7,250 in account currency, 100 times too high, and Target ROAS bidding would chase an inflated return. Use NULL when you do not want an upload to update a record. [M] Use the currency column when values come in more than one currency; adjusted-value currency is a 3-character ISO 4217 code such as USD or JPY, and the conversion's own currency is used if none is given. [M] If allow_ad_personalisation_signals and ad_personalisation hold conflicting values, personalisation is disabled. [M]

**Dynamic values from Merchant Center data.** If an account fails the conversion value data thresholds, the default conversion action value is used. [M] Another page says uploads need transactions from the last 30 days to receive dynamic conversion value reporting. [M]

**New customer value.** You can raise the value of a new customer's first purchase by adding a fraction of the average order value to it. [M]

**Hotel campaigns.** Conversion transaction values apply only to hotel campaigns, and the hotel value is numeric with up to 2 decimals. [M] Bookings not marked canceled or reconciled are billed as completed stays at the originally booked value. [M] The cost of a booking equals the reconciled value times the commission rate. [M] Worked example [I]: a booking reconciled at $400 with a 15% commission costs $400 × 0.15 = $60. Commission (per stay) bidding starts after the partner sets the commission rate as a percent of booking value in Bid Settings. Only device bid adjustments of -100% currently work with it. [M] Reconciliation uses the booking value at checkout when it differs from the value at conversion. [M]

**Shared Floodlight data.** In Search Ads 360, shared Floodlight conversions appear in the All conversions and Conversions columns of every campaign in the account, even those not managed by a Search Ads 360 bid strategy. [M]

Sources: F906, F907, F926, F927, F928, F929, F930, F931, F735, F921, F948, F949, F950, F951, F977, F978, F979, F980, F981, F990, F1006, F1037, F1039, F1040, F1058, F1059, F1078, F1079, F984, F985, F987, F988, F989, F905, F965, F966, F964, F969, F970, F1081, F1082, F1083, F1084, F1085, F1086, F1087

#### Modeled conversions in the count
The Conversions column includes both modeled and observed conversions. [M] Modeled conversions can take up to 5 days to finish processing and stabilize. [M] Google-modeled conversions may have no associated webpage, and page location is available only on devices with JavaScript enabled. [M] Uploaded conversions usually appear in reporting within 12 hours, or up to 72 hours for GBRAID and WBRAID-keyed conversions. [M]

Sources: F685, F686, F910, F911, F935, F959, F960

#### Adjusting or retracting conversions
A [**conversion adjustment**](14-glossary.md#conversion-adjustment) corrects a conversion that was already recorded. Two types exist: **RESTATE** changes the value but not the count, and **RETRACT** withdraws it completely. [M] Value columns and ROAS bid strategies are the only things a restatement changes. [M] A retraction sets value to 0.00 and removes the conversion from the conversion count. [M]

Worked example [I]: an order recorded as 1 conversion worth $120 is partly refunded. RESTATE to $90: still 1 conversion, now $90. RETRACT after a full refund: 0 conversions, $0.

Rules and limits from the help pages:
1. You must already track conversions with an order ID (transaction ID) before you can adjust them; online conversions can be adjusted only if a transaction ID was used. [M] If you set an Order ID at import, use the same one for later adjustments. [M]
2. If a manager account tracks your conversions, upload adjustments from the manager account. New conversions and adjustments must go in separate files. [M]
3. Upload adjustments at least 24 hours after the original conversion; adjustments within one day of the ad click may be ignored. [M]
4. Setting the adjusted value to 0 withdraws the conversion automatically; withdrawn conversions need no adjusted value. [M]
5. A retracted conversion, or one restated to 0, is removed from reports; later adjustments are ignored and adjusting it shows no error. It cannot be undone directly. [M]
6. Duplicate adjustments are ignored, identified by order ID, conversion name and adjustment time. Several adjustments to one conversion are processed in order of earliest adjustment time. [M]
7. To undo a retraction, re-upload the conversion as a new event. With an Order ID, use a new unique Order ID and a slightly adjusted timestamp; the same Order ID is rejected even if the timestamp changes. Without an Order ID, use a slightly different timestamp. [M]
8. Time limits: for autobidding readability, retractions and restatements can be made up to 7 days after the conversion is first recorded. [M] Outside that window adjustments can generally be made within 54 days on one page and up to 55 days on others. [M]
9. Hotel Ads: adjustments count for autobidding only within 7 days after first recording; later ones are ignored by autobidding but can be made within 55 days overall. [M]

Sources: F908, F913, F1049, F1050, F1051, F1052, F1053, F1054, F1055, F1056, F1057, F1060, F1061, F1062, F1063, F1064, F1065, F1066, F1067, F1068, F1069, F1070, F1071, F1072, F1073, F1074, F1075, F1076, F1077, F997

### 2.7 Enhanced conversions for web

#### What it is and why it exists
A normal conversion tag records that "a conversion happened" and relies on a browser cookie (a small text file the browser stores) that carries the ad click identifier, the [**GCLID**](14-glossary.md#gclid) (Google click ID, a code added to your landing-page address when someone clicks an ad), to tie the conversion back to the click. If the cookie is missing, for example because the browser blocks it or the person switches device, the tie is lost. [**Enhanced conversions**](14-glossary.md#enhanced-conversions) add a second way to make the tie: your conversion tag also sends [**first-party data**](14-glossary.md#first-party-data) (information your customers give you directly, such as an email address on a checkout form), in a scrambled form, and Google matches it to the data of signed-in Google accounts. [M]

Mechanically, Google compares the scrambled customer data with the scrambled data of signed-in Google accounts and attributes the conversion to ad events such as clicks and video views. [M] The normalising and matching happen inside a confidential computing environment (an isolated, protected processing area). [M] Customer data is described as fully encrypted and held in a secure environment before it is integrated. [M] Customer data that is not connected to a conversion is deleted. [M]

The same matching idea is used for offline imports (see section 2.9): hashed customer data in an import is matched to the same data collected on your website. [M]

Since April 2026, enhanced conversions for web and for leads are one combined setting. [M] Google Ads accepts user-provided data from website tags, [**Data Manager**](14-glossary.md#data-manager) (Google's single place for connecting and uploading first-party data sources) and API connections at the same time under this unified setting. [M] Existing users need no action to stay active, and they move to the unified status automatically only if they had already agreed to Google's customer data terms. [M]

Sources: F1099, F1101, F1108, F1169, F1183, F1091, F1306, F1307, F1098, F1290, F1291

#### Terms used from here on
- **[**PII**](14-glossary.md#pii)** (personally identifiable information): data that can identify a person, such as an email address, a phone number or a home address. Google's help pages use "user-provided data" and "customer data" for the same data when it is sent for enhanced conversions. [M]
- **[**Hashing**](14-glossary.md#hashing)**: a one-way scrambling of text. The same input always gives the same output string, but the output cannot be turned back into the input. Two parties who hash the same email get the same string, so they can match records without either sharing the readable address. [I]
- **[**SHA256**](14-glossary.md#sha256)** (SHA-256): the specific scrambling method Google requires; it outputs a 64-character hexadecimal string (digits 0–9 and letters a–f). Where the platform describes a hash transformation it supports SHA256 with hex-encoded output. [M]
- **Match keys**: the fields Google matches on. There are three: email, address and phone number. [M]

Sources: F1113, F1155, F1208, F1261

#### How hashing works in practice
The system matches strings exactly, so two copies of the same email only match if both were prepared identically before hashing. That is why the platform sets "normalisation" rules that must be applied before hashing: [I]

| Field | Preparation before hashing | Hashed? |
|---|---|---|
| Email | Trim leading and trailing whitespace; convert to lowercase [M]. For gmail.com and googlemail.com addresses, also remove periods from the part before the @ and delete the first plus sign and everything after it up to the @ [M]. Must be in a normal format such as email@gmail.com [M]; no accented characters, no consecutive dots [M] | Yes |
| Phone | E.164 international format, which includes the country code (for example +14155550123) [M] | Yes |
| First name, last name | Trim leading and trailing whitespace and lowercase, as for street address [M] | Yes |
| Street address | Same trim and lowercase rule [M] | Yes (in uploads) |
| Country, state, city, zip or postal code | None | No: do not hash [M] |
| IP address, interaction timestamps | None | No: send as plain values [M] |

Worked example. A customer types `  Jane.Doe@Gmail.com ` into a checkout form. Step 1: trim spaces and lowercase, giving `jane.doe@gmail.com`. Step 2: because it is a gmail.com address, remove the period from the part before the @, giving `janedoe@gmail.com`. Step 3: SHA-256 hash it, giving `d6117306485ed0e50afab3ac871e98f81699151f30281527d63ff5f233656c69`. Skipping step 2 would produce a different hash and the match would fail. [I] For a phone number typed as (415) 555-0123 in the United States, the E.164 form is `+14155550123`, whose SHA-256 hash is `36a2cef4ff9bf7a1abd2a93359136b870393be4106e6c5d19b72ff564f9deca4`. [I]

You have two choices on who hashes. You may send unhashed data, which Google normalises and hashes, or send data you have already normalised and hashed. [M] The platform's AI assistant says the website tag does this hashing in the browser before sending [A]. In an uploaded file, a one-time manual upload with "unhashed" selected needs no hashing because Google Ads does it, while scheduled uploads must be hashed before upload. [M] If you cannot hash yourself, the CSV template makes Google Ads hash the fields that need it. [M] Within Data Manager, "smart hashing" runs automatically with no menu selection needed. [M] In the website code snippet, values must be unhashed and variable names must match your page variables. [M] If you hash your own data, apply the normalisation steps first, then hash. [M]

All enhanced conversions data passed through the API must be String types. [M] Hashing happens only on HTTPS pages, not HTTP pages. [M]

Sources: F1336, F1092, F1093, F1104, F1105, F1115, F1126, F1127, F1135, F1162, F1163, F1167, F1178, F1189, F1190, F1191, F1192, F1193, F1202, F1203, F1204, F1205, F1207, F1254, F1255, F1284, F1302, F1315, F1316, F1317, F1318, F1323, F1324, F1326, F1327, F1330, F2653, F2654, F2655

#### What data is sent and which fields count
- At least one of email, address or phone number must be provided. [M] Email is preferred. [M]
- A phone number alone can work as a match key but is recommended together with an email. [M] One page says a phone number is only valid together with an email or with a full name and address; the other says it can be sent alone. The platform's pages disagree here, so send phone together with an email. [M]
- Address data is used only when all four fields are sent: country, first name, last name and postal code. [M]
- Sending more types of data (address, phone as well as email) improves coverage, match rate and conversion uplift. [M] If an email is also sent, Google matches on it even when the address is missing or incomplete. [M] Always pass email alongside phone and address. [M]
- Phone numbers must always include a country code. [M]
- Focus first-party data on deep conversion types such as subscriptions, sign-ups and purchases. [M]
- For file uploads: each customer may have up to 3 email addresses and up to 3 phone numbers; always include the country code, even if all customers are in one country. [M]

Sources: F1094, F1095, F1096, F1111, F1112, F1128, F1129, F1138, F1164, F1165, F1176, F1177, F1235, F1242, F1247

#### Requirements before it works
1. **Accept the customer data terms.** The status shows "not in use" until the customer data terms are accepted. [M] Data sent before acceptance is not processed. [M] Data is not collected or processed for any destination that has not accepted the terms. [M] Acceptance is done in the account's Settings under the Goals menu (or in Conversion settings), by ticking the checkbox that accepts on behalf of your company, then saving. [M] Turning enhanced conversions on is also your confirmation that you comply with Google's customer data policies. [M] Where consent for sharing is required by law, the customer data policies or the EU User Consent Policy, you must have obtained it. [M]
2. **Make the data available at the right moment.** Customer data must be on the page when the conversion tag fires. [M] If the em parameter shows only `tv.1~em` and no hashed string, the data was empty, often because it was not available at conversion time. [M] A proper em hash value is a string longer than 10 characters. [M] Some conversions lack data because the parameter was not sent when the tag fired, or because user-provided data is not on some conversion pages. [M]
3. **Use HTTPS pages** so hashing happens. [M]
4. **Set the tag up on every page** where the conversion tag is present. [M]
5. **Keep the tag-level setting on.** The "Allow user-provided data capabilities" setting in the Google tag must stay enabled for Google Ads to receive the data. [M]
6. **Ads API requirements, if you use the legacy API route:** data must be sent within 24 hours of the conversion, must include a user agent (otherwise pings are not processed) and must carry OAuth credentials (pings without OAuth are not counted). [M]

Common mistake: data sent by a method different from the one selected in Google Ads may not be processed, and methods not chosen at account level stop collecting user-provided data. [M]

Sources: F1109, F1110, F1116, F1118, F1120, F1122, F1123, F1125, F1126, F1157, F1159, F1160, F1161, F1166, F1186, F1233, F1234, F1243, F1246, F1372, F1097

#### Three ways to set it up, and which to choose
Enhanced conversions for web can be set up through Google Tag Manager, the Google tag, or the Google Ads API. [M] The first two are described in section 2.2 and 2.3 (the tag and Tag Manager).

| Route | How data reaches Google | When it fits |
|---|---|---|
| Google tag (automatic detection) | The tag scans the page for strings matching an email pattern or the data types you configured [M] | Quickest; least control |
| Google tag or Tag Manager with CSS selectors or JavaScript variables | You name the page elements or variables that hold the data [M] | Data sits in predictable page fields |
| Code snippet (in-page code) | Your page code supplies hashed or unhashed customer data [M] | Maximum accuracy; the platform says manual in-page code or the API is likely to give more benefit than the automatic method [M] |
| Google Ads API | Your server sends the data [M] | You have a developer; the API needs an active Google Ads account, a Google Cloud project with the API enabled, and OAuth 2.0 credentials [M] |

Priority when sources overlap: data from a code snippet takes priority over automatically detected data. [M] An event tag's `user_data` parameter can override the tag-wide setting. [M] Conversions defined by URL can use enhanced conversions only via the JavaScript or CSS-selector options or automatic enhanced conversions. [M] Either the site owner or a developer must be able to add code to the website. [M]

Decision: if the checkout exposes the email in a stable field and you want speed, start with automatic detection; if match quality is low or the data is not on the page automatically, move to code snippet or selectors; if the data lives only on your server, use the API. [I]

Sources: F1130, F1148, F1149, F1158, F1179, F1180, F1228, F1229, F1230, F1250, F1272, F1301, F1312, F1351, F1371

#### Where the settings appear and what they control
- A dropdown in the Enhanced conversions panel selects how user-provided data is set up and managed. [M]
- Turn it on in the "Customer data use" panel when creating a conversion action, at account level or at conversion-action level. [M]
- To turn it off for the whole account, clear the checkbox in the "Enhanced conversions for web" panel and save. [M] Turning it off does not change existing conversion data. [M]
- Turning off user-provided data in the Google tag stops all products and accounts using that tag from receiving it. [M] To stop collection at tag level for events, set `user_data` to an empty value. [M]
- If tags wait for consent before loading, all data sent to Google is treated as consented; selecting "Yes" to auto-mark data as consented confirms all data is post-consent. [M]
- Under consent mode, when `ad_user_data` is denied, use of personal data for online advertising is disabled, including user-provided data. [M]
- "Conversion-based customer lists": ticking "Turn on conversion-based customer lists" lets Google use user-provided data to build customer lists from your conversions. [M]

Sources: F1146, F1150, F1151, F1168, F1172, F1187, F1188, F1210, F1232, F1292, F1294

#### How long until results show
Enhanced conversions need up to 30 days of training before their impact appears in reporting. [M] Enhanced conversion data is included in reporting for an action after its web learning period ends. [M] The coverage rate appears within hours of requests being sent. [M] The "data strength uplift" metric estimates the percentage of extra conversions reported over the past 14 days; conversion actions using only enhanced conversions for web are not yet in the initial rollout of that card; low uplift usually means too few events carry valid, consented customer signals. [M] Conversion Lift (Google's incrementality test) flags a setup if hashed data is on under 30% of API conversion pings compared with tag conversions, and drops all data if web API, web tag and app conversions are mixed on one action. [M] Turning enhanced conversions off keeps past data. [M]

Sources: F1100, F1124, F1133, F1136, F1185, F1231, F1244, F1303, F1304, F1305

#### Common mistakes (summary)
Not hashing zip or country is correct; hashing them is a mistake. [M] Sending phone without country code, forgetting the Gmail period rule, placing data after the tag fires, serving over HTTP, and enabling the feature without accepting the customer data terms all produce empty or unmatched data. [M]

Sources: F1093, F1122, F1126, F1128, F1162, F1166

### 2.8 Enhanced conversions for web setup and diagnostics

#### Setup through the Google tag or Tag Manager
For new conversion actions you can set up enhanced conversions with the Google tag or Google Tag Manager. [M] Enhanced conversions can also be set up at account level, covering the whole account. [M] For Tag Manager, follow Tag Manager's own instructions to finish setup there. [M]

Procedure (an ordering I assembled from the platform's separate statements) [I]:
1. Confirm you can comply with the enhanced conversion customer data policies and accept the customer data terms. [M]
2. Choose the setup method in the Enhanced conversions panel (tag, Tag Manager or API). [M]
3. Choose how customer data is collected: automatic detection, CSS selectors or JavaScript variables, or a code snippet. [M]
4. Keep "Allow user-provided data capabilities" on in the Google tag. [M]
5. Verify with Tag Assistant (Google's browser tool for checking tags). [M]
6. Check the diagnostics report. [M]

For a user-provided data event tag in Tag Manager, the trigger must be a form submission for enhanced conversions to work; with that tag, email, phone and address are detected automatically on pages visited before the conversion page. [M]

Placement: tags placed too low in the page code can delay triggering and miss session data from users who leave early. [M] If a user leaves before the tracking code runs, the GCLID is never sent and the click is not linked to the session. [M] Cookies must be available in the browser at conversion so GCLIDs and AUIDs (an Analytics identifier) can be matched. [M]

Sources: F1342, F1363, F1365, F1156, F1173, F1232, F1234, F1374, F1364, F1184, F1182, F1367, F1224, F1335

#### The API option and session attributes
The Google Ads API suits advertisers with a developer. [M] Access is obtained by applying for API access on the API overview page; a developer token and the API Center in a manager account are no longer needed. [M]

When no GCLID exists, offline conversion import users can send hashed user-provided data, wbraid/gbraid, or `session_attributes` instead. [M] Google Ads uses `session_attributes` only when the other identifiers are absent. [M] The field has six sub-fields; send all six, though only four are required. [M] Named required sub-fields include `gad_source` (identifies ad traffic from the URL), `gad_campaignid` (the campaign that drove the click) and `session_start_time_usec` (when the session began, in microseconds). [M] Recommended storage size is 5 KB; if it exceeds that, change the field size with your CRM provider. [M] `ClickConversion.session_attributes_encoded` requires API v19 or later; JavaScript users set it there, users without JavaScript set `session_attributes_key_value_pairs`; in Data Manager, the provided JavaScript creates the field. [M]

Restriction: from February 2, 2026, the Google Ads API no longer accepts new adopters of session attributes or IP address data in conversion imports; accounts not allowlisted get an error. [M] Importing session attributes with click identifiers and user-provided data is recommended to maximise performance for those already allowed. [M] From October 3, 2025, GBRAID, GCLID and user-provided data can share one row per conversion upload without an error. [M] Each conversion event needs a timestamp plus a GCLID, user-provided data or a BRAID. [M] If original conversions used GBRAID, adjustments can only use order ID. [M]

Sources: F1375, F1251, F1252, F1345, F1381, F1382, F1383, F1384, F1385, F1386, F1387, F1388, F1389, F1390, F1391, F1392, F1393, F1394, F1265, F1266, F1333, F1334

#### Reading the diagnostics report
Open Diagnostics from the navigation menu on a conversion action's page; hovering over the status and choosing Diagnostics opens the report filtered to that action. [M] The report shows whether enhanced conversions are working. [M] The tag diagnostics report becomes available about 48 hours after implementation on one help page and about 72 hours on another; a separate page says status can take up to 48 hours and that no status after 72 hours likely means a setup problem and no data arriving. The platform's pages disagree on 48 versus 72 hours, so wait 72 hours before concluding. [M]

| Symptom | Likely meaning | What to do |
|---|---|---|
| Status "not in use" | Customer data terms not accepted | Accept terms in Settings [M] |
| No status after 72 hours | No data arriving | Recheck setup and tag [M] |
| em shows only `tv.1~em` | Data empty at fire time | Make data available before tag fires [M] |
| Data on some pages only | Parameter missing on those pages | Set up on every page with the tag [M] |
| Alert "missing or invalid OAuth" | Legacy Ads API only | Fix OAuth credentials [M] |
| Alert "missing enhanced conversions data" | Email or address missing (legacy API) | Send email or address [M] |

EC Assist (a validation helper) can currently check whether code or API implementation works but cannot give troubleshooting steps; it may not work if tags or user data are in an iFrame; enhanced conversions must already be set up first. [M] Some conversions recorded through enhanced conversions may have no associated webpage. [M]

Where the root cause is found (for example missing data on a page), enhanced conversions can be set up manually with Tag Manager or the Google tag. [M]

Sources: F1346, F1376, F1397, F1352, F1353, F1240, F1241, F1370, F1379, F1109, F1186, F1246, F1243, F1117, F1119, F1258, F1259, F1260, F1378, F1373

### 2.9 Offline conversion import (general)

Some of the outcomes an advertiser cares about happen away from the website: a sales team closes a deal weeks after a web form was filled in, or a customer buys in a shop. The ad platform's tag cannot see these events. **Offline conversion import** ([**offline conversion import**](14-glossary.md#offline-conversion-import)) is the method of sending those events back to Google Ads after the fact, so that each one is linked to the ad click that started the journey and counted as a [**conversion action**](14-glossary.md#conversion-action) (a defined outcome that Google Ads counts). Smart Bidding (Google's automated bidding, which sets bids per auction from predicted conversion outcomes) can then learn from real revenue or qualified leads instead of from raw form fills. [M]

A CRM (customer relationship management system, the database where a sales team records leads and deals) is not required. The help pages say any system that captures lead information can be the source, and a Google spreadsheet is given as an example. [M] The CRM-specific lead stages (which stage of a sales pipeline should be sent as a conversion) are covered in module 08.

Google's published case studies show the intended effect, and each is the advertiser's own result as reported by Google. Learning Care reported 4 times as many student registrations and a 22% drop in cost per lead after feeding sales-qualified leads from its CRM into automated bidding. Level reported a 72% increase in lead-to-enrollment conversion rate and a 24% decrease in cost per enrollment after uploading lead scores as offline conversions; its score was built from two years of the advertiser's CRM history using proximity to campus, program match, brand affinity and channel. [M] Wpromote sent sales-qualified CRM leads to automated bidding in Performance Max and AI Max for Search. [M] Google's stated best practice is to agree on one primary metric tied to revenue or qualified pipeline value, not to raw lead counts. [M]

Sources: F1409–F1412, F1421, F1674

#### How an imported conversion is linked to a click

An import only works if Google can tell which ad click, or which person who clicked, the conversion belongs to. There are two routes.

1. **Click identifier route.** When auto-tagging (the account setting that makes Google Ads append tracking parameters to the landing-page address) is on, Google Ads adds a **[GCLID](14-glossary.md#gclid)** (Google Click ID, a unique string identifying one ad click) as the `gclid` parameter of the landing-page URL. The advertiser's website must capture it, store it with the lead record, and send it back with the conversion. Auto-tagging must be enabled for this route. [M] GBRAID (the equivalent identifier for some app-to-web iOS traffic) is accepted in standard imports with external attribution, and Google recommends uploading it through Data Manager rather than legacy methods. [M] With this route, the `gad_*` parameters also have to be captured from all landing pages, attributed to conversions and imported, and the `gad_campaignid` value should consistently carry the valid campaign ID of the ad click. [M]
2. **Customer-data route** (enhanced conversions for leads, below). The advertiser sends [**first-party data**](14-glossary.md#first-party-data) (information the advertiser itself collected from its customers, such as an email address) about the lead, hashed, and Google matches it to signed-in Google users who clicked. At least one attribution identifier must be provided, or the address fields must be mapped; address fields are required only when no attribution field is mapped. [M] Google recommends using the lead's email address as the identifier. [M] Phone numbers must be in E.164 format (see 2.10). [M] An event containing only an IP address may be uploaded when a click cannot be mapped; IPv6 gives the best accuracy and IPv4 is also accepted. [M]

A click's GCLID is kept for 90 days only. Older clicks cannot be imported. [M]

Sources: F1444, F1446, F1450, F1419, F1534, F1536, F1544, F1561, F1654, F1655, F1736, F1872, F1580, F1711

#### Time limits and delays

| Rule | Value | Condition |
|---|---|---|
| Maximum gap between click and conversion for a GCLID upload | 90 days | A conversion uploaded with a GCLID must happen no more than 90 days after the click; later uploads are not imported and do not appear in statistics [M] |
| Same limit for enhanced conversions for leads uploads | 63 days | Uploads more than 63 days after the last click are not imported [M] |
| Minimum click age | 6 hours | A "Click too recent" error means the click is under 6 hours old; retry after 6 hours [M] |
| Retry when a click is still being processed | 12 hours on one help page; 6 hours (scheduled upload) on another | The two pages give different waits for a click still in processing; waiting the longer period is safe [I] [M] |
| Conversion time versus click time | Conversion cannot be earlier than the click | If the error says the conversion date precedes the click date, add 1–2 days to the conversion time or check the time zone [M] |
| Time until reporting | up to 24 hours (Salesforce path); 24–48 hours (general imports) | Appears in reports after processing [M] |

A worked example of the 90-day and 63-day limits [I]: a click on 1 March can have a GCLID conversion uploaded up to 30 May (90 days later). The same click can have an enhanced-conversions-for-leads upload only up to 3 May (63 days later). A deal that closes on 15 May is therefore importable by GCLID but not through the enhanced-conversions-for-leads route.

The two limits are both true; they apply to different upload types. Google's help pages also say that when the delay between click and conversion is long, it takes longer to see complete conversion metrics. [M] Imported conversions are reported against the time of the original ad impression or click, not the upload date, and reporting by upload date is not supported. [M] So a conversion uploaded today may raise a figure for a date weeks ago.

Sources: F1419, F1422, F1503, F1504, F1505, F1438, F1420, F1626, F1418, F1439, F1441, F1442, F1453, F1884, F1571

#### Upload frequency and how Smart Bidding uses imports

Smart Bidding optimizes for whichever conversion actions are included in the Conversions column (the "primary" ones). [M] Google's guidance on feeding it:

- Upload at least daily, or on a consistent schedule such as every 2 days or weekly if daily is impossible. [M] Google strongly recommends uploading as frequently as possible, for example daily, and each import should include one extra day of data because conversions within one day of the click may not yet be recorded. [M]
- Run consistent daily uploads for one to two conversion cycles before adding the offline conversion to the Conversions column. [M] (A conversion cycle is the typical time from click to conversion for that business.)
- Before switching to value-based bidding (bidding on conversion value, not count), upload consistently for at least 4 weeks or 3 conversion cycles; the same guidance suggests at least 15 conversions per month at account level. [M]
- Late uploads are deprioritized by Smart Bidding and may not qualify for enhanced conversions matching. Google asks that data arrive within 24 hours of the conversion. [M]
- Uploading a full year of historical purchase data does not improve current campaign performance. [M]
- If an advertiser uses a conversion that is also counted from several systems, the same file sent by several methods is counted once, so use one method per upload. [M]

Worked example [I]: a business has a 20-day sales cycle and uploads once a week. A lead that becomes a customer on day 20 is reported at the next weekly upload, up to 7 days later, so bidding learns about it on day 27 at worst. Uploading daily reduces that delay to about one day.

Sources: F1692, F1500, F1501, F1690, F1691, F1656, F1579, F1589, F1718, F1737, F1746, F1660, F1625, F1870

#### What modeling does and does not cover

Google fills gaps in measurement with conversion modeling (statistical estimates of conversions it cannot observe directly, used under specific conditions such as limited cookies, device IDs or consent). [M] Modeled conversions are reported at the same granularity as observed ones, including totals, attribution path and values, and Google builds separate models for each channel and for each interaction type (impressions or clicks). [M] The consent mode modelling page states a threshold of 700 ad clicks over 7 days per country and domain grouping, and the "How to improve your modeling" page says 100 clicks per day per country and domain grouping, required for basic and not for advanced consent mode (section 2.13). [M] The modelled online conversions page gives no click figure. [M] Offline conversion imports, and accounts with very few weekly conversions, may not receive some types of modeling. [M] Conversion values can also be raised retroactively for several days while modeling is finalized. [M]

Practical meaning: an imported offline conversion is counted as uploaded. It is not filled in by statistical estimation, so missing identifiers or late uploads become permanent gaps. [I]

Sources: F1423, F1424, F1425, F1434, F1435, F1468, F1759, F2656, F2657

#### Goals and permissions

When setting up conversions for leads, Google highly recommends the goal **Qualified lead** or **Converted lead**, because these tell bidding which leads turned out to be real. [M] Other suggested lead goals include Book appointment and Request quote. [M] Mark a user as a valid lead, or advance them in follow-up email sequences, only after they click a verification link (double opt-in). [M] When measuring online and offline conversions, the advertiser must also obtain consent for that collection where the law or Google policy requires it, and follow local regulations on cookie consent when collecting the GCLID. [M]

Sources: F1416, F1428, F1474, F1524, F1560, F1559, F1635, F1712

#### The upgrade path: from offline conversion import to enhanced conversions for leads

**Enhanced conversions for leads** ([**enhanced conversions for leads**](14-glossary.md#enhanced-conversions-for-leads)) is the newer method. The Google tag on the website captures the lead's contact details when the form is submitted and sends them to Google in hashed form (**[hashing](14-glossary.md#hashing)** turns text into a fixed-length code with a one-way algorithm, here **[SHA-256](14-glossary.md#sha256)**, so the original cannot be read back). Later the advertiser uploads the same contact details, hashed, together with the sale, and Google matches the two. [M]

Google describes the benefits as more accurate reporting, easier import, and engaged-view and cross-device attribution compared with plain offline conversion import. [M] It calls offline conversion import a legacy feature without the durability features of enhanced conversions for leads. [M] Google's own figure: advertisers that added first-party data to GCLIDs saw a median 10% increase in conversions versus standard offline imports. [M] The Google Ads uplift metric compares the advertiser's setup against a standard website tag for online conversions, or against GCLID-only imports for offline conversions; it does not change how conversions are billed or optimized. [M]

Requirements and steps, as stated by the help pages:

1. Opt in to enhanced conversions for leads in the account, and have the Google tag on the website. [M]
2. Set the conversion goal to Qualified lead or Converted lead. [M]
3. Create or upgrade the action in Google Ads under Goals > Summary > + New conversion action, or from Tools > Data manager. [M]
4. Reconfigure the existing import feed to include the new parameters on all conversion events when available, and upload all offline conversion events, including ones that did not come from Google Ads. [M]
5. Watch both actions in parallel. One help page says to wait 1–2 conversion cycles or 4 weeks before turning off the old import and then make the new action primary and the old one secondary; another says to wait the longer of 3 conversion cycles or 4 weeks. The pages disagree on the number of cycles, so a cautious choice is the longer one. [M] [I]
6. If reported conversions rise after the upgrade, consider changing the CPA (cost per acquisition) or ROAS (return on ad spend) target, because the target was set against a smaller conversion count. [M]

Rules and cautions:

- One conversion action uses either enhanced conversions for leads or regular GCLID-based import, not both. [M] A GCLID-only template used while enhanced conversions for leads is active can cause upload errors. [M]
- The upgrade means appending data to the existing offline conversion action. Data Manager or the Google Ads API is recommended; the upgrade is also available through third-party tools such as HubSpot and Zapier. [M]
- To disable offline import for an action, untick Import from external data sources (for example CRM) under Upload Conversions, then save. [M]
- The "Unknown clicks" error is generally expected and can be ignored when enhanced conversions for leads is used. [M]
- A diagnostic flags when under 1% of offline imports carry personal data without a GCLID, which suggests that non-GCLID conversions are being filtered out. [M]
- When comparing reported conversions with the upload, use the upload results file, because some conversions may have been rejected. [M]

Worked example of the upgrade timing [I]: a business whose sales cycle is 30 days runs both actions side by side. The longer rule gives 3 cycles = 90 days, which is longer than 4 weeks, so the old import stays primary until about day 90. The shorter rule gives 1–2 cycles = 30–60 days.

Sources: F1415, F1416, F1451, F1462, F1463, F1464, F1475, F1476, F1477, F1519–F1523, F1532, F1565, F1568, F1569, F1606, F1667, F1808, F1809, F1825, F1827, F1417, F1430, F1440, F1747

#### Legacy changes and the Data Manager API

Several older routes have ended, and the timeline matters when reading older guides.

- **Salesforce legacy integration:** support ended on 31 May 2025. Data now has to move to Data Manager. [M] Upgraded Salesforce connections keep their previous scheduled or not-scheduled state, and Expected Revenue is preserved for opportunities but not supported for leads. [M]
- **Data Manager API for uploads:** since 15 June 2026, offline conversion import and enhanced conversions for leads uploads run through the Data Manager API and are blocked in the Google Ads API. Developer tokens that sent no request between January and June 2026 are not allowlisted for legacy access. [M] The help pages also say all new users must use the Data Manager API for conversion imports, and that offline imports through the legacy API match only on GCLID and do not support personal-data matching. [M]
- Enhanced conversions for leads now accepts only Data Manager files; advertisers still using a legacy file format must upgrade. [M]
- Google recommends Data Manager as the fastest and easiest way to set up or upgrade to enhanced conversions for leads. [M] If an advertiser has not adopted offline import, Google recommends starting directly with enhanced conversions for leads. [M]

**[Data Manager](14-glossary.md#data-manager)** is the Google Ads area (Tools > Data manager) where data sources are connected, tag settings are managed and uploads are configured; 2.12 describes it in detail.

Sources: F1443, F1493, F1497, F1498, F1757, F1875, F1511, F1554, F1566, F1836, F1761, F1881, F1876, F1567, F1664

---

### 2.10 Import file format and errors

This section lists what an upload file must look like and what to do when it is rejected. Most rules below come from the store-sales, offline conversion and adjustment help pages; where a rule is specific to one file type, it is said so. The exact column list is in the template inside Google Ads, and no help page found here lists every column, so check the template before the first upload.

#### File types, size and basic structure

- Accepted bulk-upload formats: .csv, .tsv, .xls, .xlsx and Google Sheets. [M] Other formats, including scheduled CSV uploads, are limited to 50 MB, about 100,000 transaction rows. [M] A file above the size limit cannot be uploaded. [M] By simple division, 50 MB over 100,000 rows allows about 500 bytes per row [I].
- Every row must have the same number of entries as the header has columns. [M] In a CSV file, any comma inside an entry must be wrapped in quotes. [M] Example [I]: a product name `Boots, brown` must appear as `"Boots, brown"`, otherwise the row shows an extra column and fails.
- Column headers must be the exact English names in the template, and removing a column (the Google Click ID column in a conversion import, or any column in an adjustment sheet) makes the import fail. [M] Headers and the file link must stay identical on each refresh of a linked file, and a copy of the file with new data may not be detected, so update the original. [M]
- Custom variable values in the file must exactly match those defined in the account. [M]
- For a Google Sheets data source in Data Manager, the user needs Editor access, and only the first sheet is read. [M]
- Use one upload method per upload: the same file sent by several methods is counted once. [M]

Sources: F1645, F1618, F1413, F1636, F1637, F1644, F1657, F1510, F1681, F1578, F1670, F1551, F1552, F1414, F1509, F1824, F1625

#### Identifiers, phone numbers and addresses

| Field | Rule |
|---|---|
| Customer identifiers (store sales upload) | At least one email, phone number or address in each upload [M] |
| Phone number | E.164 format: 11–15 digits with a plus sign and country code, no dashes, parentheses or spaces. Example [I]: a US number 415-555-0100 becomes +14155550100 [M] |
| Postal code | Must include the required number of digits, for example 5 for US codes [M] |
| Pre-hashed data | Leave Country and Zip unhashed [M] |
| Attribution | At least one attribution identifier, or mapped address fields [M] |
| Transaction ID | Optional in offline import, but best practice for purchase conversions [M] |
| Geolocation header (server-side) | Preferred header X-Forwarded-CountryRegion, ISO 3166-2 format, for example US-CA [M] |

Hashing: if you hash customer data yourself, check the data file format first; Google can also hash plain data. [M] Customer names, emails and phone numbers must be hashed in store sales data (see 2.11). When Google hashes the data, it uses SHA-256. [M] If data sent through the API is not hashed with SHA-256, pings may be unresolved. [M]

The **transaction ID** ([**transaction ID**](14-glossary.md#transaction-id)) is a unique order or conversion reference. With it, Google can recognize that an online tag event and an uploaded row describe the same sale, and can later adjust or retract the row.

Sources: F1619, F1621, F1627, F1628, F1584, F1544, F1576, F1661, F1631, F1679, F1703, F1753

#### Conversion time and time zone

Conversion Time must use one of the accepted date formats listed in the template, and the value must include time-zone information. [M] To include a zone, use one of the last four formats in the table, and in the offset formats replace the placeholder with a GMT offset of plus or minus and four digits. [M] Entering a time zone ID is the recommended way to set the zone. [M] For a file where some rows lack a zone, set a fallback time zone in the interface. [M] In the Salesforce path, the time zone value is set to the account's time zone in HHMM form, for example -0800 for US Pacific. [M] The "convert date and time" transformation is added by default to the conversion date and time columns in Data Manager. [M]

Worked example [I]: the account time zone is US Pacific and the conversion happened at 14:30 on 5 May. In an offset format this is written as `2026-05-05 14:30:00-0800` (the exact pattern must be one of the template's formats). If the zone is missing and the system assumes a zone ahead of the real one, the conversion can appear earlier than the click and be rejected, which is why the "conversion precedes click" error is usually a time-zone problem.

Sources: F1622, F1623, F1624, F1665, F1666, F1751, F1545, F1662, F1632, F1418

#### Common errors and fixes

| Error or symptom | Cause | Fix |
|---|---|---|
| Conversion date precedes click date | Conversion time earlier than the click, often a zone mismatch [M] | Add 1–2 days to the conversion time or correct the time zone [M] |
| Click too recent | Click less than 6 hours old [M] | Retry after 6 hours [M] |
| Click still being processed | Google has not yet processed the click [M] | Re-upload after 12 hours (6 hours on the scheduled-upload page) [M] |
| Conversion older than the limit | More than 90 days after the click (63 for enhanced conversions for leads) [M] | Cannot be imported; upload sooner next time [M] |
| Transactions older than 90 days before upload date (store sales) | Outside the processing window [M] | Not processed [M] |
| Unknown clicks | Expected with enhanced conversions for leads [M] | Can be ignored [M] |
| File fails to import | A column was removed, or the Google Click ID column is missing [M] | Restore the template columns [M] |
| Upload errors with a GCLID-only template | Enhanced conversions for leads is active on the action [M] | Use the Data Manager format instead [M] |
| Upload counted once | Same file sent through two methods [M] | Use one method [M] |
| SFTP "file not found" with correct credentials | Path is relative to the home directory [M] | Use a double slash after the domain so the server does not assume the home directory [M] |
| SFTP will not connect | Wrong port or credentials [M] | Default port is 21; set another with a colon and the port after the path; username, password and correct path are required [M] |
| Review row errors alert | 75% or more of rows fail [M] | Alert is Urgent; read the Runs table in the integration details view [M] |
| Unsupported Browser (tag-side enhanced conversions) | Legacy browser at conversion [M] | Retry in updated Chrome [M] |
| Salesforce API isn't active | API is off in Salesforce [M] | Enable it in Salesforce settings [M] |
| Fix in Salesforce not showing | Delay [M] | Up to 24 hours [M] |
| Re-upload of transactions rejected or overwritten | Earlier upload still processing [M] | Confirm earlier uploads are processed before re-uploading [M] |

Worked example [I] of the 75% threshold: a file of 2,000 rows where 1,500 fail is exactly 75% and triggers the Urgent alert; 1,400 failures (70%) does not.

If the cause is an HTTPS import, the URL must follow the pattern `https://[ip|domain]/path/filename` and end in .csv or .tsv. [M] For a Google Cloud Storage source the path must include the bucket name and the object name. [M]

Sources: F1418, F1438, F1420, F1626, F1422, F1504, F1648, F1440, F1578, F1667, F1625, F1506, F1507, F1456, F1457, F1633, F1630, F1508, F1634, F1669, F1649, F1486, F1460

#### Adjusting and retracting imported conversions

Once a conversion is uploaded it can be corrected:

- A retraction removes a conversion; a restatement changes its value. Both update the Conv., Conv. value and All conv. value columns and therefore affect CPA and ROAS bidding. [M]
- For conversions with an order ID (transaction ID), adjustments use the order ID. Without one, an offline conversion can be adjusted using the GCLID and conversion time; if a GCLID is used instead of an order ID, its timestamp must match when the offline conversion was created. [M]
- Adjustment time must be after the conversion time and before the upload time, and must use a listed date format such as MM/dd/yyyy HH:mm:ss. [M]
- Upload all orders you want to adjust: orders not attributed to a Google Ads click cannot be found. [M]
- A retracted imported conversion must be undone before it can return to reports. [M]

The **new customer** parameter (the flag that marks a purchase as coming from a customer who has not bought recently) cannot be used in file-based offline uploads. [M] Where it is available, it is true for a customer who has not purchased in the stated period; 540 days is the recommended and default lapse window but is not required. [M]

Sources: F1588, F1590, F1591, F1592, F1593, F1671, F1672, F1433, F1629

#### Checklist before uploading

1. Auto-tagging is on, and the click identifier or customer identifier for each row is present. [M]
2. The click is at least 6 hours old and no more than 90 days old (63 for enhanced conversions for leads). [M]
3. Conversion time has a time zone and is not earlier than the click. [M]
4. Phone numbers are E.164, postal codes have the right digits, and data is hashed with SHA-256 (or left for Google to hash). [M]
5. Headers match the template exactly, no column removed, all rows have the same count of entries, commas quoted. [M]
6. Transaction ID is included for purchases so later adjustments and de-duplication work. [M]
7. Custom variable values match the account. [M]
8. File is under 50 MB (about 100,000 rows) and not sent through two methods. [M]
9. Required consent has been obtained for the data. [M]
10. After the upload, open the results file, not just the conversion column, to see which rows were rejected. [M]

Sources: F1446, F1438, F1422, F1504, F1418, F1621, F1628, F1679, F1681, F1636, F1510, F1576, F1414, F1618, F1625, F1635, F1417

---

### 2.11 Store sales and store visits

Online ads can lead to purchases in a physical shop. Google offers two ways to measure that. **Store sales** measurement counts in-store transactions linked to ad interactions. The advertiser either uploads its own transaction data, or, if eligible, receives counts or default-based values with no upload. Google's help pages also use the term "store visits" for the alternative measure of people who visited a shop; Google's pages do describe store visits (see section 2.9 of [module 10](10-measurement.md)): visits within 30 days of a click, with reporting thresholds that are not disclosed. This section covers store sales only.

#### Who can use it, and the three modes

- The upload instructions apply only to advertisers allowlisted for store sales upload; others may get store sales counts, default-based values, or Google automated solutions without uploading data. [M]
- Store sales measurement with values is the recommended option for offline retail sales. [M]
- The default-value variant gives automatic conversion counts while relevant thresholds are maintained. [M] If no eligible in-store transaction data exists in the last 30 days, the default conversion action value is used as the value for store sales. [M] If the account fails the conversion-count thresholds, no store sales reporting is available. [M]
- The Diagnostics page for store sales exists only if the account has the store sales conversion action. [M]

Sources: F1676, F1684, F1709, F1730, F1731, F1732, F1729, F1728

#### Which transactions to send

Store sales uploads must contain only in-store transactions, not online, phone or online-pickup sales. [M] Google recommends uploading all customer-associated sales, with a transaction upload rate of 1 (meaning the share of all transactions you upload; 1 means all of them). [M] The page notes that the transaction upload rate does not currently affect store sales reporting. [M] Transactions whose custom variable value does not match the account are reported as uncategorized. [M]

Sources: F1726, F1620, F1682, F1683

#### File format and hashing

1. Prepare the data as an Excel, CSV or Google Sheets file. [M]
2. The file has two header rows: one for upload metadata and one for the customer-transaction column names. Column names must be the exact English names from the template. [M]
3. Customer names, email addresses and phone numbers must be hashed. You may hash them yourself with SHA-256 or let Google Ads hash them. [M]
4. Each upload needs at least one email, phone number or address, with phone numbers in E.164 and postal codes with the right number of digits. [M]
5. If you upload pre-hashed data, leave Country and Zip unhashed. [M]
6. Before uploading, tick the compliance checkbox and state whether the data is unhashed private customer data or hashed data. [M]

**Personally identifiable information** ([**PII**](14-glossary.md#pii)) is information that can identify a person, such as name, email or phone number. The hash step exists so Google receives a code instead of the readable value; Google then matches the code against codes made the same way from its own users' data inside a confidential computing environment. [M] [I] Worked example [I]: `jane@example.com` is first normalized (lower case, no spaces), then run through SHA-256, giving a 64-character code; two systems that normalize identically produce the same code, which is why normalizing before hashing matters.

Sources: F1677, F1680, F1681, F1678, F1679, F1619, F1621, F1628, F1584, F1724, F1719, F1703, F1753

#### Upload methods

| Method | Notes |
|---|---|
| Upload a file in Google Ads | Recommended start if you have never uploaded; manual uploads limited to 5 files per 2-hour period regardless of size [M] |
| Scheduled import from Google Sheets, HTTPS or SFTP | Schedule daily or weekly at any time of day; choose from Upload a file, Google Sheets, HTTPS or SFTP in the Select source menu [M] |
| Data Manager or Google Ads API | Suited to large volumes or frequent updates; the CRM must be integrated with the API [M] |
| Store sales partner | Partner connects to the API and uploads directly into your account [M] |

With Upload and apply, processing starts only after all rows are uploaded. [M] Transactions older than 90 days before the upload date are not processed. [M] Before re-uploading, confirm the earlier upload is already processed. [M] Customers who upload offline data manually must complete a consent attestation in the product interface. [M]

Sources: F1685, F1686, F1687, F1688, F1689, F1831, F1725, F1526, F1527, F1528, F1722, F1723, F1648, F1649, F1489

#### Timing windows and Smart Bidding

- Google Ads updates store sales reporting only for dates up to 35 days before the upload date. [M] Worked example [I]: an upload on 20 December can update reporting back to 15 November.
- If there are no transactions in the last 30 days, reporting switches to default value. [M]
- Advertisers should upload consistently, with recent transactions from the last 30 days and ideally the last 14 days. [M]
- For Smart Bidding to respond to offline conversions, upload at least daily, or on a regular schedule such as every 2 days or weekly. Run consistent daily uploads for one to two conversion cycles before adding the conversion to the Conversions column, because Smart Bidding optimizes for whatever is in that column. [M]
- Data should arrive within 24 hours of the sale for best results; late uploads are deprioritized by Smart Bidding. [M]

Value example from the help pages: $1,200 in sales, $200 in Google Ads costs and $600 cost of goods gives an ROI (return on investment) of 50%. [M] Check: profit = 1,200 − 200 − 600 = 400, and total cost = 200 + 600 = 800, so 400 / 800 = 50% [I].

Sources: F1727, F1728, F1650, F1690, F1691, F1692, F1737, F1746, F1716

#### Store sales custom variables

A custom variable is an extra field that lets the advertiser break store sales into categories, for example product category. Rules:

- Eligible only if the account has store sales measurement set up and is uploading transaction data; the feature is automatically available to qualifying advertisers, and the Store sales tab is restricted to allowlisted customers. [M]
- Each custom variable can have up to 20 values, and only one variable can be active at a time; enabling one pauses the other. [M]
- Use the Item level when the variable tracks items within a basket, such as product categories. [M] After creating a new variable, upload the last 90 days of transaction data to it. [M]
- If a data partner handles uploads, tell the partner when a variable is activated or deactivated. [M]
- To create one, choose the Store sales tab, then the plus button. [M]

Sources: F1693, F1694, F1695, F1696, F1697, F1698, F1699, F1700, F1701, F1702, F1426, F1427

#### Consent

From March 2024, store sales uploads used with Customer Match need consent for ad personalization, and store sales data is usable for Customer Match only where consent is granted. [M] Advertisers uploading non-Google data, such as enhanced conversions for leads or store sales, should review the customer-data policies. [M]

Sources: F1714, F1715, F1713

---

### 2.12 Multi-source conversions and transformations

#### What multi-source conversions are

A normal website conversion is counted from the Google tag. The same real-world sale usually also exists in a backend system (the shop platform or CRM) that may hold more complete information, for example a later cancellation. **Multi-source conversions** let one website conversion action receive events from the tag and from an additional offline data source, and Google Ads de-duplicates them. The feature is in beta, so some advertisers may not have access yet. [M]

How it works, step by step:

1. The advertiser has a website conversion action recorded by the tag. [M]
2. In Data Manager, an additional data source (for example an e-commerce backend or CRM, the complete and authoritative record of the relevant transactions) is attached to that same action. [M]
3. Each event carries a **transaction ID**. Google Ads matches transaction IDs from both sources inside the same conversion action to avoid double counting; the ID must be unique per conversion and match between tag and offline data. [M]
4. For the first 14 days, the new source's conversions are in a non-biddable trial: they appear in reporting but are not used in bidding. After the trial they become biddable automatically, even if diagnostic alerts remain. [M] Worked example [I]: set up on 1 March, bidding starts using them on 15 March.

Limits and cautions:

- The Data Manager UI currently allows one additional offline source per website conversion action. [M]
- Not available for imported Google Analytics conversions or URL-based conversion actions, and non-website conversions cannot use it because it needs a tag plus offline data. [M]
- Do not place both the original action and the new multi-source action in the same campaign goals. [M]
- Add a convert date and time transformation to the conversion date and time field. [M]
- Via the Data Manager API, set the action you want to supplement as the destination. [M]
- Upload within 24 hours of the conversion. [M]
- Google also recommends uploading backend records such as CRM entries through Data Manager in addition to the tag, using the same transaction ID. [M]

Diagnostics: open Goals > Summary > Diagnostics tab. The Urgent status means urgent issues, for example conversion values that differ by more than 10 times or missing transaction ID matches. [M] The "Tag has stopped sending data" alert appears when no tag data has arrived for 7 days. [M] The missing-transaction-ID alert currently applies only to multi-source conversions. [M]

Sources: F1837, F1838, F1839, F1840, F1841, F1842, F1843, F1844, F1845, F1846, F1847, F1848, F1849, F1850, F1851, F1867, F1868, F1869, F1870, F1871, F1818, F1819, F1820, F1880

#### The Data Manager as the single place to connect data

Data Manager is under Tools in Google Ads (in Campaign Manager 360 it is under Floodlight). [M] It holds the Google tag settings (Manage next to the tag gives installation instructions), consent and default personal-data settings, audience data sources, and Google Analytics and Firebase links. [M] To connect a source: Tools > Data manager > + Connect Product. A connection can be created first and linked later to a use case such as a conversion action or customer list, and an existing connection can be reused by adding a conversion action or audience under Usage. [M] A new offline measurement setup stays inactive until a data source is connected, and conversion shells with no source need one added. [M] Connection options are Direct connection, Third-party integration by Zapier, and Partner integration. [M]

| Source | Requirements and limits |
|---|---|
| Upload a file / Google Sheets | Editor access; first sheet only; Google Drive requires Admin access to the Google Ads account; Drive types: Sheets, CSV, TSV, XLS, XLSX [M] |
| HTTPS | File URL, username, password; file URL ends in .csv or .tsv [M] |
| SFTP | Username, password, correct path; needs no data preparation or fixed template; default port 21 [M] |
| Salesforce | Order, Lead and Opportunity objects; not sandbox environments; choose Lead or Opportunity as the SObject; Customer Match and audience personal-data import not supported (use Zapier) [M] |
| PostgreSQL, Redshift, Oracle | Reachable from the internet; credentials with read access to the table; PostgreSQL asks for location, port, username, password, database name; for Oracle choose Track conversions from clicks [M] |
| HubSpot | Data updated before each import; enforced quota; paused alert when quota reached; plan upgrade needed to resume [M] |
| ActiveCampaign | API Access URL and Key; always-on connection; if Deal object is chosen, a "becomes" filter is required [M] |
| Zoho CRM | History tracking must be enabled (off by default, needs Module Customization permission); downgrade deletes the history data; always-on connection [M] |
| Zapier | Third-party; works with CRMs Zapier supports; sends conversions and values in real time [M] |

For database and SFTP connections, all 27 Data Manager IPv4 ranges must be allowed in firewalls; missing even one can cause intermittent timeouts or rejected connections, because Data Manager uses a pool of IP addresses. [M]

Worked example [I]: a firewall that allows 26 of the 27 ranges lets some uploads through and blocks others, which looks like random failures instead of a clean "cannot connect".

Sources: F1765, F1766, F1768, F1775, F1777, F1796, F1797, F1798, F1789, F1814, F1830, F1853, F1854, F1855, F1856, F1861, F1526, F1509, F1824, F1548, F1549, F1858, F1859, F1486, F1487, F1456, F1457, F1758, F1792, F1793, F1499, F1794, F1795, F1799–F1801, F1802, F1803, F1530, F1832, F1833, F1512, F1513, F1515, F1516, F1658, F1659, F1860, F1537, F1538, F1539, F1540, F1653, F1603, F1604, F1605, F1787, F1804, F1806, F1813, F1834

#### Transformations

Transformations are rules that reshape the incoming data during field mapping so it fits what Google Ads expects. They are added during mapping through Actions > Transform. [M] Rules:

- Multiple transformations on one field run from top to bottom. [M]
- Recommended transformations are applied automatically and can be changed or supplemented. [M]
- Not every transformation is available for every source. [M]
- Compute hash can be applied manually after other transformations, in the chosen order. [M]
- Multiply multiplies a column by a constant decimal; Merge fields appends a second column's value to the source field after a separator. [M]
- A split delimiter must be exactly one character (a space is allowed), and in the transformation settings occurrence must be at least 1. [M]
- A fallback time zone can be set for rows lacking one. [M]

Worked example [I]: a CRM stores deal value in cents (12500). Multiply by 0.01 gives 125.00 in currency units. A name column "Lee Kim" split on the space gives "Lee" and "Kim"; transformations run in listed order, so splitting must come before hashing if the hash should apply to the parts.

Sources: F1786, F1784, F1783, F1778, F1779, F1780, F1781, F1773, F1782, F1785

#### Data sharing and combining sources

Automatic detection of data and a code snippet can be combined, and code snippet data takes priority over automatically detected data. [M] Data uploaded from other sources must also be labelled with user consent. [M] Linked Google Analytics properties are managed under Data manager. [M] Combining multiple offline systems requires merging them into one file or table before bringing them into Google Ads. [M] Commerce media audience sharing between partners is limited to eligible partners and is not available to partners in the EEA, UK or Switzerland; accepting linking requests does not give the commerce partner direct access to the advertiser's Google Ads account. [M]

Sources: F1770, F1764, F1811, F1558, F1739, F1740, F1741, F1864

---

### 2.13 Consent mode

#### What consent mode is and what it is not
Many websites ask visitors whether they agree to be tracked, using a pop-up called a consent banner. [**Consent mode**](14-glossary.md#consent-mode) is a set of settings and signals that lets Google's tags (the pieces of code on your site that measure visits and conversions) read the visitor's answer and change their behaviour to match it. Precisely: when a visitor denies consent, the tags stop storing cookies (small files kept in the browser) and send pings (small messages) to Google instead [M]. When a visitor grants consent, the tags work in the normal way and only use cookies after consent has been given [M]. Every piece of data sent to Google while consent mode is enabled carries the consent information [M].

Three limits matter from the start:
- Consent mode does not include its own banner. It works with the banner you set up to collect consent [M]. A banner built by hand must be connected to consent mode through Google's consent API [M], and you remain responsible for meeting regulatory standards [M].
- Consent mode only communicates a choice. You must collect consent where the law or a Google policy requires it [M], and you must confirm that consent was collected by passing the signals to Google's tools [M]. Google lists two ways to send consent from websites and apps: Google consent mode, or the IAB Transparency & Consent Framework (an industry standard for passing consent choices) [M].
- Turning consent mode on also turns on conversion modeling, which fills gaps in conversion data when observable data is missing [M]. Modeling is explained below.

For the European Economic Area (EEA), advertisers must follow Google's EU user consent policy (EU UCP, also written EUUCP) to use ad personalization and measurement with tags or SDKs that send data to Google [M]. For EEA users you collect consent for the use of personal data and share the consent signals with Google [M]. Consent is required in the EEA, the United Kingdom and Switzerland [M]. A banner used with consent mode must comply with this policy [M].

Sources: F1893, F1931, F1932, F1933, F1936, F1948, F1992, F2006–F2010, F2040–F2042, F2074, F2104, F2111, F2154

#### The four consent signals
Consent mode has four consent types. Each is set to `granted` or `denied`. They are not one switch: each controls a different kind of data use.

| Signal | What it controls when denied | Notes |
|---|---|---|
| `ad_storage` | No new advertising cookies may be written on the web [M]. Requests go through a different domain so previously set third-party cookies are not sent [M]. Ad-click information in the full page URL is used only to approximate traffic measurement [M]. The Google Ads cookie follows this status [M]. | To stop Google Ads using its cookies and IDs, set the default `ad_storage` to denied [M]. If `ads_data_redaction` is true, Google Ads also redacts the GCLID (Google click ID) and DCLID identifiers in consent and conversion pings [M]. |
| `analytics_storage` | No Google Analytics cookies are set or read, and cookieless pings go to Google Analytics instead [M]. Analytics uses those pings for modeling to fill measurement gaps [M]. | Fields you set yourself, such as `user_id` and custom dimensions, are still sent normally [M]. |
| `ad_user_data` | Conversion pings are sent as cookieless pings because several cookies are limited [M]. Export of conversions keyed by click ID to ad platforms is limited, for example bidding optimization based on Analytics conversions [M]. | Required for measurement uses such as enhanced conversions and tag-based conversion tracking [M]. |
| `ad_personalization` | Personalized advertising is disabled; remarketing in Google Ads, Display & Video 360 and Search Ads 360 receives no data [M]. | Personalized advertising needs both `ad_user_data` and `ad_personalization` granted [M]. |

Why four and not one: the first two describe storage on the device. The last two were added to the consent mode API later, as the "version 2" parameters, to carry the consent that EU rules require for sending user data to Google and for personalized ads [M]. Sites that already use consent mode but do not run personalized advertising such as remarketing need no action [M]. Sites that use consent mode and rely on ad personalization should implement version 2 [M]. A Google-certified consent management platform (CMP, a vendor tool that runs the banner) updates to the newest version automatically [M]. An advertiser who keeps their own banner must implement version 2 themselves if they need personalized advertising [M].

An older setting does a similar job. Adding the `gtag('set')` command with `allow_ad_personalization_signals` set to false turns off remarketing data collection for all configured Google Ads accounts [M]. Turning personalized advertising off this way gives the same result as setting `ad_personalization` [M]. If the two disagree, personalization is disabled, so implement `ad_personalization` if you want visitors' choices honoured in both directions [M]. Google recommends against disabling `send_page_view` or `conversion_linker` because it makes conversion measurement less accurate [M].

Sources: F1894, F1946, F1947, F1949–F1954, F1930, F1961–F1974, F2044, F2045, F2110, F2245

#### Basic versus advanced consent mode
The two modes differ in one thing: whether Google's tags load before the visitor answers the banner.

| | Basic consent mode | Advanced consent mode |
|---|---|---|
| When Google tags load | Not until the visitor interacts with the banner [M] | As soon as the visitor arrives on the website or app [M] |
| Before the visitor answers | No data at all goes to Google, not even the default consent state [M] | Tags load with consent defaults set to denied, unless configured otherwise, and send cookieless pings [M] |
| After the visitor answers | Default states are sent first, then the updated states after the user consents [M] | Full measurement data is sent only after consent is granted [M] |
| If the visitor denies | Nothing is sent [M] | Cookieless pings continue [M] |

"Cookieless ping" means a message to Google that carries consent status and limited technical details but does not read or write cookies. Pings can include the user agent, screen resolution and IP address [M]. Consent-state pings are sent from every page with consent mode enabled, and some tags also send one when consent changes from denied to granted [M].

Why the difference matters: in basic mode, a visitor who never accepts leaves no trace, so Google has nothing to learn the behaviour of unconsented visitors from. In advanced mode the pings from unconsented visitors are the raw material for modeling. Google states that blocking Google tags until the visitor interacts with the banner stops Google verifying consent choices and may lose data [M]. If Google tags are delayed or blocked until consent, modeled conversions are less accurate and Google Analytics behavioural modeling is unavailable [M]. A banner used for advanced mode must not block tags from firing before consent [M]. To use advanced mode with a CMP banner, check whether the banner's settings block Google tags [M].

Where Google says each mode is required or allowed:
- With a CMP partner banner installed, a website can use basic or advanced mode [M].
- For Conversion Lift (Google's incrementality study), basic mode is not enough; advanced mode version 2 is needed when campaigns target the EEA, the UK and Digital Markets Act regions [M]. The same help page says advanced mode is required only for EEA-targeting campaigns, and that it lets tags send cookieless pings before the visitor interacts with the banner [M].
- For Google Analytics 360 properties, advanced mode sends no additional events and does not raise event-based billing [M].

How to read the defaults: Google's help pages describe the advanced-mode default in two ways. One page says tags load with defaults set to denied unless configured otherwise [M]. Another says the system treats users as consented unless a choice is made, with regional differences for the EEA, Switzerland and the UK [M]. The pages do not reconcile these, so the safe reading is to set the default explicitly. For regions that require consent, Google says default consent must be denied, following the EU UCP [M].

Sources: F1895–F1902, F1924, F1925, F1955, F1973, F1980, F1982, F2017, F2093, F2094, F2112, F2151, F2240

#### What is measured, and what is modeled, when consent is denied
Four layers exist, in order of how much data they use.

1. Consented visitors: full measurement. When all consent options are granted, the full page URL, including GCLID or DCLID click information, is collected [M].
2. Denied visitors in advanced mode: cookieless pings only, with ad-click information in the URL used just to approximate traffic [M]. In basic mode there is no data at all [M].
3. Conversion modeling: Google fills in conversions it cannot observe. It does so for users who have not consented to cookies, using data about your consent rates [M]. It does this only if your tags meet a data collection threshold [M]: one page words it as 700 ad clicks over 7 days per country and domain grouping, another as 100 clicks per day per country and domain grouping, required for basic and not for advanced consent mode, and the pages do not say whether these are one condition [M]. See [10 section 2.8](10-measurement.md#28-conversion-modeling) for how modeled conversions are reported. Modeling also applies when browsers block cookies or shorten their time windows [M]. Google does not use IDFA or other data covered by Apple's ATT policy, so conversions from ATT-affected traffic are modeled [M]. To get the best modeling, make sure the website accepts arbitrary URL parameters [M].
4. Reporting the effect: **consent mode impact** is the conversion uplift after consent mode is implemented, measured as modeled conversions divided by observed conversions [M]. It is calculated for each domain and country pair and refreshed every week [M].

Worked example [I]: suppose a domain and country pair has 800 observed conversions in a week and Google adds 80 modeled conversions. The ratio is 80 / 800 = 0.10, a 10% uplift. For scale, Google reports that Air France saw a 9% conversion uplift after implementing consent mode in European markets [M]. That is one advertiser's reported result, not a benchmark.

Timing and gaps:
- Impact results can appear as soon as 7 days after consent mode is implemented, if the volume and modeling thresholds are met [M]. Consent mode must have run for at least 7 full days [M]. Results can be missing for that reason alone [M].
- The active status can take 48 hours to appear in Google Ads, or up to 2 weeks in some cases [M].
- Gaps in modeling can occur when consent mode is not detected on 100% of pages [M]. For full modeling benefit, implement it correctly on all pages [M].

Sources: F1903, F1904, F1911, F1912, F1914–F1919, F1937, F1987, F1989, F1991, F1997, F2057, F2121, F2122, F2150, F2656, F2657

#### Where you see consent mode in the product
- Conversion action page, Diagnostics tab (top page menu): consent mode impact results [M]. Its status and active status also appear in conversion diagnostics after implementation [M].
- Tracking status hovercard: shows "Conversion modeling for consent mode is active" once consent mode is implemented [M].
- Tag Assistant (Google's tag debugging tool): the Consent tab. Google recommends verifying consent mode with it [M]. The earliest and latest Consent events should show `ad_storage`, `ad_personalization`, `ad_user_data` and `analytics_storage` set [M]. The "On-page Default" column should be Denied before the visitor interacts with the banner [M]. An empty Consent tab means consent mode is not implemented or the Google tag is blocked [M].
- Mobile apps: on Android, Analytics debug mode must be enabled (it is automatic on emulators) and stays on until disabled with the `adb setprop` command [M]. Version 1 signals appear as one line in the debug logs and version 2 signals as two lines [M]. The `first_open` event must not be sent until the user's consent choices have been sent through consent mode [M].

Diagnostics that point to a consent problem:

| Diagnostic | Fix |
|---|---|
| EEA ads personalization consent | Upgrade to consent mode version 2 [M] |
| Consent mode out of order | Place the consent commands in the correct order [M] |
| 0% consent rate | Appears when `ad_user_data` denied is always sent regardless of location; this gives a 0% consent rate [M] |

Sources: F1920–F1922, F1960, F1985, F1986, F1990, F1993, F2045–F2047, F2060–F2064, F2093

#### Defaults, regions, overrides and command order
Consent mode works through two commands. A **default** command sets the state before the visitor answers. An **update** command is sent when the visitor interacts with the banner [M].

- The default command must be set before any Google tag fires, or tags behave as if consent mode is not in use [M]. This is why CMP guides insist the consent code sits at the very top of the `<head>` of every page, before the CMP script [M].
- With a CMP banner, set defaults for at least `ad_storage`, `analytics_storage`, `ad_user_data` and `ad_personalization` [M]. Consent defaults can differ by visitor region [M]. You also need defaults for all regions not listed separately; this is done in a second default call [M]. Google suggests commenting out consent types you do not plan to use [M]. Sample code defaults all types to denied as a placeholder until you set your own values [M].
- Decide for each region whether the banner is opt-in (visitor must accept) or opt-out, and check that consent mode is on in each region where you plan to use it [M]. Regions are written as ISO 3166-2 country codes, comma-separated [M].
- In Google Tag Manager, add a consent category for each of the four types and set the global default, then add region-specific defaults for places where consent is denied by default [M]. For each third-party tag, set which consent types it should monitor so it follows the signals [M].
- Other consent settings are Wait for update (in milliseconds; how long a tag waits for the banner answer), `url_passthrough` and `ads_data_redaction` [M]. Google suggests considering URL passthrough to keep the origin of the visit [M].

Consent mode override (a setting in the Google tag): sets default consent to denied for chosen regions, replacing defaults in your website code [M]. It only works when Manage default consent settings is set to No [M]. It applies only to the tag it is set on, so set it on each Google tag [M]. It makes Google Ads or Analytics treat data as not consented until Google receives a signal from the website [M]. If consent mode is already in use, the tag's default consent settings are not applied [M].

Built-in and additional consent checks (in Tag Manager): `ad_storage` and `analytics_storage` should appear under Built-In Consent Checks [M]. Additional Consent Checks default to Not set, meaning no extra checks [M]. Using consent mode together with extra consent checks on the same tags makes them malfunction [M]. Only unblock tags that support consent mode, and replace legacy tags that do not [M]. If automatic blocking is switched off for all Google tags, no tags lacking consent mode support may remain [M]. The guidance applies to Google Analytics, Google Ads, Floodlight and Conversion Linker tags [M].

Sources: F1926–F1929, F1939–F1945, F1994–F1996, F2000, F2001, F2002, F2030, F2031, F2038, F2053, F2054, F2084, F2096, F2101, F2102, F2187, F2188, F2241

#### Uploads, imports and the API
Consent applies to data you send to Google as well as to the tag.
- You must obtain user consent where applicable for data uploads [M]. Uploaded data such as store sales must include consent signals to keep using Customer Match personalization [M].
- Consent signals for EEA users must be passed for ad measurement [M]. In upload files, the Ad User Data column accepts Granted, Denied or Unspecified [M]. It is required with store sales plus Customer Match where the EU UCP applies [M]. The consent requirements also cover ad personalization [M]. Ad User Data and Ad Personalization default to unset [M]. Granted sets the desired status to grant; Denied sets it to deny and empties the CPS list [M].
- For store sales with EEA data, pass values for both `ad_user_data` and `ad_personalization` to keep Customer Match [M]. Via the Google Ads API, use version 15 or newer and send consent parameters [M].
- On imports with a consent field, populate it. Leaving it empty may make conversions unattributable [M]. Without consent signals you lose ad personalization capabilities [M], and a user who denies consent has their data excluded from measurement and personalization [M].
- For app or API conversions, `ad_user_data` is required in the EEA, the UK and Switzerland [M]. `&eea=1` means the user is in the EEA, so set `ad_user_data` then; `&eea=0` means not in the EEA [M]. Set `ad_user_data` to `eu_consent_policy` in consent-required regions; other regions can be `granted` or the regional default [M]. The EEA parameter must be set on all conversions to meet European rules [M].

Sources: F1905, F1907–F1910, F1913, F1934, F1935, F1975–F1978, F2074–F2080, F2107–F2109

#### Data transmission controls and the tag gateway
Data transmission controls need consent mode to be active first [M]. They let you choose:
- Prevent transmission of advertising data: no advertising data is collected until consent is granted [M].
- Prevent transmission of behavioural analytics data: blocks analytics collection when `analytics_storage` is denied, which affects basic site measurement and behavioural modeling [M].
- Prevent diagnostics data transmission: diagnostic collection is blocked until consent [M].
- Transmit limited advertising data only: shares just aggregate data and identifiers when advertising consent is not granted [M].

Turning on the Google tag gateway (a way of serving Google tags through your own domain, covered in section 2.4) changes when Google tags fire. If consent actions affect your tags, adopt consent mode and review your consent settings [M]. Sites that use consent mode must turn off the automated script setup for the gateway [M].

Sources: F2065–F2070, F2071–F2073, F2099, F2100

#### Setup checklist (website)
1. Set up a consent banner that follows the EU UCP, applied to visitors in the EU, EEA and UK [M]. An existing opt-out banner must be changed to opt-in before consent mode is used there [M].
2. Choose basic or advanced mode. Decide whether your banner blocks Google tags [M].
3. Set consent mode on in the banner or CMP settings. Google-certified CMPs must have it enabled [M].
4. Set defaults before any Google tag, with region rules, for all four types, and send an update when the visitor chooses [M].
5. If using the Google tag override, set it on every tag and keep Manage default consent settings at No [M].
6. Check that no tag lacks consent mode support, and remove extra consent checks on the same tags [M].
7. Verify in Tag Assistant: all four types appear in Consent events and the On-page Default is Denied before the banner answer [M].
8. Check that consent mode is detected on all pages [M].
9. Wait at least 7 full days, then read the Diagnostics tab [M].

Common mistakes: placing the consent code after the CMP script or after tags [M]; blocking tags in a way that stops pings you wanted in advanced mode [M]; leaving the default as denied for everyone including non-EEA visitors can produce a 0% consent rate diagnostic if the denial is sent regardless of location [M]; copying a CMP code sample without changing its region list [M].

Sources: F1906, F1928, F1944, F1960, F1979–F1982, F1985, F1986, F1989, F1998, F1999, F2007, F2016, F2017, F2032, F2033, F2047, F2165

#### Consent management platform notes (as of December 2026)
Google publishes short guides for many CMPs. What they say, grouped:

| CMP or platform | Point the help page makes |
|---|---|
| Integrated partners | A partner can set up the banner and consent mode inside the Google tag interface [M] |
| iubenda | Consent mode is active by default in every configuration [M] |
| WordPress plugin (Google-published guide) | The banner and consent mode v2 are enabled by default after activation [M]; for each Google service you choose a reference region, Ireland or the United States [M] |
| Cookiebot | Basic mode applies only to third-party tags [M]; for advanced mode, assign to Google's own tags the trigger you would normally use [M]; choose the storage type each tag needs [M]; manual installs add the default state as a script before the Google tag [M] |
| Usercentrics | Consent mode is on by default in the configuration [M] |
| Termly | Defaults are under Advanced Consent Mode Settings [M]; set Consent Mode to On under Consent Settings [M]; two plans, Basic or Pro [M]; republish and reload to see the banner [M] |
| Commanders Act | The Google Consent Mode toggle must be ON [M] |
| Complianz (WordPress) | Consent mode is enabled in the wizard under Statistics, Configuration [M] |
| BigCommerce | Enable under Settings, Security and Privacy by checking Cookie Consent Tracking [M]; enabling the banner enables consent mode automatically [M] |
| Cookie Information template | Install the plus Consent Mode v2 template from the Tag Manager gallery [M]; one row per overridden setting, default denied, with ISO 3166-2 codes in the Region box [M] |
| Secure Privacy | Switch on the Google consent mode toggle on the Installation page [M] |
| TrustArc (CCM) | Enable Integrate CMP with Google Consent Mode [M]; consent code goes in the head with the CMP script at the very top [M] |
| Sourcepoint | The Tag Manager template sets defaults by region [M] |
| Mandatly | Toggle Enable Google Consent Mode ON [M]; the default script is needed only when Execute Google Tags Before Consent is ON, which gives advanced mode; OFF gives basic mode, where default tags fire only after banner interaction [M] |
| My Agile Privacy | Each parameter defaults to denied, recommended for maximum compliance [M] |
| Clickio, CYTRIO, Acceptrics, Duda | Enable the Google Consent Mode v2 setting or toggle; regions can be set in the CMP tag [M] |
| Sites in the EU and EEA on one CMP | Google recommends leaving that CMP's own Google Consent Mode defaults turned off, and setting them through the banner instead [M] |

Sources: F1981, F2003–F2005, F2011–F2015, F2020–F2029, F2036–F2039, F2048, F2049, F2051, F2052, F2059, F2082–F2092, F2095

### 2.14 Personal data in URLs and custom parameters

#### Personally identifiable information in URLs
**[PII](14-glossary.md#pii)** (personally identifiable information) is data that identifies a person, such as a name, email address or phone number. Google's rule is that you must not pass it to Google through tags or URLs unless a feature is designed for it. Two exceptions: PII may go in a transaction ID only within the specific Google Analytics and Google Ads features designed for it, and only if hashed [M]. Hashing turns a value into a fixed code that cannot easily be reversed; Google Ads' compute-hash option is applied automatically to PII fields such as email and phone number [M]. The breach rule does not apply to Google services covered by the Google Ads Data Processing Terms [M].

How the problem arises: a web form with no method defined sends its fields using GET, which writes them into the page URL [M]. A tag reading that URL then sends the personal data on. Any tag on a page can collect PII even if you did not pass the data on purpose [M].

How you find out: advertisers passing PII receive weekly breach notice emails from ads-noreply@google.com listing URLs and data segments [M]. Each notice shows how many times PII was detected from a URL in the past 7 days [M]. If you select the acknowledge option while still fixing, the policy team sends an updated URL list every week [M]. Anything after `#` in a URL is not used for list rule evaluation [M].

How to fix:
1. Set `method="post"` on the form tag, which Google prefers, so form data stays out of the URL [M].
2. Replace PII in URLs with a unique site-specific identifier or a UUID (a random unique ID) [M].
3. Do not simply remove the tags that pass PII: the underlying URL problem must be fixed [M].

Related rules on files you upload: custom variables and their values must not contain PII or sensitive categories [M]. Offline data containing PII must be hashed before entry [M]. Upload files must not carry extra columns beyond the template or unhashed personal information, except in a one-time manual unhashed upload [M]. Adjustment files must not contain extra columns or personal data such as phone numbers and email addresses [M]. For enhanced conversions with PII, a conversion can be uploaded only if it happens no more than 63 days after the click [M]. Global parameters are read by all Google tags on the site and should hold only non-sensitive data [M].

Formatting before hashing: remove spaces before, after and between names [M]; for gmail.com and googlemail.com addresses remove all periods before the domain [M]; a phone number for enhanced conversions for leads must include a country code [M]; if the site does not collect a field, remove that field from the code instead of leaving it blank [M]; the setup needs at least one PII field, not necessarily email [M].

Sources: F2117, F2119, F2120, F2129–F2131, F2146, F2149, F2153, F2175, F2198–F2209, F2210, F2222

#### URL parameters that carry click and campaign information
Several parameters are not PII but are needed for measurement:
- **GCLID** (Google click ID): added when auto-tagging is on, so turn auto-tagging on [M]. GCLID and UTM parameters are lost if a landing page redirects [M], and redirects can stop Analytics identifying traffic as paid search [M].
- **BRAID** (GBRAID and WBRAID): add whenever available to keep conversion reporting privacy-safe [M]. Campaign dimensions may show as (not set) with these parameters because Analytics received no data for them; add UTM parameters as a fallback [M].
- **gad_source** and **gad_campaignid**: Google-ad URLs now carry gad_source, and gad_campaignid identifies the campaign behind a conversion [M]. They are added at the end of the final URL, before any fragment [M].
- Some sites reject extra parameters and show error pages, which breaks tracking [M]. To test, add a gad_source parameter after existing ones and before any `#`: start with `?` if the URL has no question mark, `&` if it has [M]. If the test returns an error, allow gad_source on the site [M].
- Cross-domain measurement adds parameters to URLs; a working setup puts the linker parameter `_gl` in the URL on the destination domain [M].
- `landing_page_url` must be the full, accurate landing page URL, not a placeholder, internal path or partial URL [M]. Omit it if you do not have an accurate one [M]. It and `landing_page_referrer` can be removed from the helper function to reduce field size [M].

How conversion URLs appear in reports: query parameters such as IDs are dropped, so conversions with different IDs are grouped under one URL [M]. iOS conversions may have no webpage, so the URL can show as unknown [M]. Proxy and firewall software can clear or falsify the referrer, making referrer-based URLs inaccurate [M]. Conversions defined by URL can match the exact URL (URL is), a partial URL (URL contains) or a prefix (URL starts with) [M]; URL conversions suit simple page-load tracking [M]. The tag signals Google Ads to record a success when the conversion page loads [M].

Sources: F2122, F2135, F2136, F2157–F2162, F2170–F2172, F2173, F2177–F2186, F2189–F2192, F2105

#### Custom variables and custom parameters
Two different things share the word "custom".

Custom variables (for conversions): extra labels you attach to a conversion. They are found under the Goals icon [M]. Levels are Cart level (the whole transaction, such as customer type) and Item level [M]. A variable must be active before upload; Google Ads rejects uploads that refer to inactive ones [M]. Choose Save and Enable to start using a new variable, or Save Only to keep uploading to the last active one [M]. Values cannot be changed or removed once saved, so make them accurate [M]. In upload files, include the value column only when variables are used and named in the parameters row [M], formatted as a `cv:variable_tag` column [M]. Parameters from a conversion tag must be activated in Google Ads before their data is recorded [M]; after activation, data is available for segmentation in a few hours [M]. Custom variables are not supported on enhanced conversions for leads uploads for Conversion Lift [M].

Custom parameters (for dynamic remarketing tags): names may use letters, digits and underscores, must not start with a digit or contain spaces [M]; use the full name such as `flight_destid`, not `destid` [M]; separate with commas [M]; do not wrap numbers in quotes [M]; for the image tag, the parameters are appended to the pixel URL with ampersands HTML-encoded as `&amp;` [M]; on offer detail pages the destination ID must match the ID in your feed [M]. The event snippet belongs on pages tracking remarketing events such as product, cart or purchase confirmation pages [M]. Transaction data must be sent using the global site tag with the required parameters [M].

Sources: F2116, F2118, F2123–F2128, F2133, F2168, F2213–F2218, F2224–F2226, F2276

### 2.15 Importing from Google Analytics

#### What importing key events means
Google Analytics (GA4) measures events on your site. An event you mark as important is a **[key event](14-glossary.md#key-event)** (earlier called a goal). Instead of putting a Google Ads tag on the confirmation page, you can import a key event into Google Ads and treat it as a conversion action. The path is Conversions, Create conversion action, Import [M]. The Analytics property must be linked to the Google Ads account, because data cannot flow otherwise [M]. Data sharing options, such as importing audiences and campaign and cost data sharing, must be enabled for the linked property [M]. Analytics pings are sent from each page where Analytics is implemented, on load and when events are logged [M]. The GCLID can be used to link data between Google Ads and Analytics [M]. Auto-tagging must be on for this [M]. Platform connectors such as One.com can track Sales or Page view key events using a G- measurement ID [M].

Sources: F2230, F2242, F2243, F2255, F2258, F2259, F2282, F2158

#### Trade-offs against native tag conversions
| Topic | Imported Analytics conversions | Native Google Ads tag conversions |
|---|---|---|
| Enhanced conversions | Conversions measured by importing Analytics goals cannot use enhanced conversions [M] | Enhanced conversions (section 2.7) apply to tag-based conversions [I] |
| Dating | Google Ads dates a conversion by click date; Analytics and backend systems may use the conversion date, so counts can differ by day [M] | Not stated on the pages reviewed |
| Redirects | A redirect on the landing page can stop Analytics identifying paid-search traffic [M] | Redirects can also drop GCLID and UTM parameters [M] |
| Status refresh | Reporting and diagnostic statuses can take up to 48 hours to refresh for imported GA4 conversions [M] | Up to 24 hours [M] |
| Consent | Only events with consent are used to supplement conversion data [M]. Delayed or blocked tags reduce modeling and Analytics behavioural modeling [M] | Not stated separately on the pages reviewed |
| Tag setting | Disabling `send_page_view` or `conversion_linker` makes measurement less accurate [M] | The advice is given for Google tags generally [M] |

Worked example [I]: a visitor clicks an ad on Monday and buys on Thursday. Google Ads books the conversion on Monday (the click). A backend system or Analytics view by conversion date books it on Thursday. A weekly comparison across a Sunday boundary can therefore disagree without either system being wrong.

Sources: F2240, F2245, F2246, F2256, F2257, F2266, F2268, F2162

#### Switching between sources
The help pages in this set do not give a step-by-step procedure for switching from native tag conversions to imported key events, or the reverse. Practical consequences follow from the table above: imported conversions lose enhanced conversions, and counting both sources for the same purchase can double count (section 2.6) [I].

Sources: F2246, F2255

### 2.16 Shopify and platform integrations

**Shopify** is a hosted shop-building service. A Shopify store does not let you freely edit every page's code the way a hand-built site does, so Google provides a ready-made connector instead: the **Google & YouTube app**, installed from the Shopify App Store. This section explains what the app does, how to move older tracking into it, how to avoid counting the same sale twice, and why putting Google tags in Shopify's "custom pixel" feature is not supported. [M]

#### What the Google & YouTube app does
Google recommends that Shopify advertisers install the app, because it adds the Google tracking code automatically. [M] Before installing it, review the list of permissions it asks for. [M] Connecting an account costs nothing; setup needs an active Shopify account and, for the older manual route, a Google-provided JavaScript code box. [M]

What the app sets up, step by step:
1. You install the app from the Shopify App Store and connect a Google account. That Google account must be a direct administrator of the Google Ads, Google Analytics or Merchant Center account you connect. [M]
2. The app lets you connect only one account of each product type, and it links only one Google Ads account directly. It works for a single Google Ads customer ID and cannot set up tagging across a manager account (MCC, a Google Ads account that manages several client accounts) or across several customer IDs from one Shopify store. Extra accounts must be set up by hand, with conversion IDs and labels or by adding Google tags manually. [M]
3. Linking a Google Ads account creates a purchase **conversion action** in Google Ads and sets it as the account default. [M] A conversion action is the named thing you count (here, a purchase).
4. Once the Google tag is added through the app, Shopify ecommerce events and their parameters are measured. [M]
5. On the app's Settings tab you review tags and settings. The Google tag setting lists the tags that connected accounts already load on the site and lets you add more by tag ID. [M] Remove any tag ID you do not recognize or do not own. [M]
6. To manage a Google Ads conversion inside the app you must be an Admin of the connected Google Ads account. [M] You can turn on enhanced conversions by selecting Turn on on the Settings page, and you can switch conversion tracking back on there later. [M]
7. To confirm which Google Ads account is connected, open Shopify admin, then Sales channels, then Google & YouTube, then Settings, where the Customer ID is shown. [M]

The app also marks new customers: on an upgraded thank-you page it treats an order as from a new customer when it is the customer's first order in the store. [M] If you also use the "Add custom conversion ID/label" option, ticking it sends the chosen Shopify events to Google Ads or Floodlight destinations. [M] (Floodlight is the conversion-tracking system of Google's Campaign Manager and Search Ads 360 products.)

If the account cannot be connected (for example you are not an administrator), tags can still be migrated without connecting it, and the app can set up Google tags and conversion events directly. [M] Floodlight account types are not supported by the app's account linking. [M]

Sources: F2286, F2287, F2293, F2294, F2295, F2296, F2297, F2338, F2339, F2340, F2347, F2368, F2369, F2373, F2374, F2375, F2378, F2383, F2393, F2394, F2395, F2396

#### Google Analytics events from the app
When the Google Analytics integration is on, looking at the shopping cart sends a view_cart event to Google Analytics, and five events that were already collected from Shopify now carry new event data. [M] To keep this new data out of Google Analytics reports, filter on the shopify_event_name parameter. [M] Disconnecting the Google Analytics integration in the app's settings stops all Google Analytics data from the app, purchase events included. [M]

Sources: F2289, F2290, F2291, F2292

#### Migrating existing tags
Shopify is retiring older ways of placing tags. The pages Google publishes give these dates and conditions:

| Group | Deadline to migrate tags and upgrade the Thank you and Order status pages | What happens otherwise |
|---|---|---|
| Shopify Plus merchants | 28 August 2025 | Shopify imposes critical limitations on the store |
| Non-Plus merchants | 26 August 2026 (already passed as of December 2026) | Same |

[M] Legacy tagging methods are incompatible with the new post-checkout pages, so a tag that is not migrated breaks. [M] The order matters: migrate Google tags first, then upgrade the Thank you and Order status pages. [M] Set tags up in the app before fully upgrading those pages, so data collection can begin. [M] After the upgrade, set the Google tag in the app to primary. [M] A legacy Google Analytics tag that had not been migrated by 2 February 2025 would have been converted by Shopify into a custom pixel. [M] The pages reviewed do not say what the "critical limitations" are.

Migration procedure:
1. Install the Google & YouTube app first if you already set up measurement some other way. [M]
2. The app detects the Google tags that the Thank-you and Order status page updates affect. [M] Before accepting its migration recommendations, audit the tags on your Shopify site by hand so only correct tags end up configured. [M]
3. If you cannot access the Google account that owns a tag, you can still migrate it, but the suggestions are less accurate; you can untick the tag or choose Skip for now in the dropdowns. [M]
4. The app does not copy custom in-code settings it does not support. If a tag has such settings, adding it does not carry over your previous settings. [M] Custom settings and code-based customizations may not be available, because of Shopify sandbox limits. [M]
5. Floodlight conversions that have no Shopify event selected are not migrated. [M]
6. Move Google tags out of Google Tag Manager containers on Shopify sites and configure them directly in the app, because Tag Manager cannot be set up through the app. [M]
7. For third-party (non-Google) tags, work with that tag provider, since many have their own Shopify apps. [M]
8. If you use third-party product sync (sending your product list to Google by another tool), turn off the app's product sync while onboarding so measurement does not break. [M] The app also verifies and claims your website during onboarding, and the product URL domain must be in Shopify's domains list for the claimed store to work. [M]

Sources: F2330, F2331, F2332, F2333, F2334, F2335, F2342, F2343, F2344, F2345, F2346, F2347, F2348, F2354, F2355, F2362, F2363, F2364, F2367, F2370, F2384, F2385, F2386, F2387, F2388, F2389, F2390, F2391, F2392, F2438

#### Avoiding duplicate counting on Shopify
Duplicate counting happens when the same purchase is reported by two tags: for example the app and a leftover storefront tag or custom pixel. The help pages give these rules.
- Make the new app conversion primary, and remove legacy tags, to avoid duplicate measurement. [M] (A **primary conversion** is one that counts toward the Conversions column and bidding; see the earlier sections of this module.)
- Check for duplicate tags whenever conversions arrive from both the app and the storefront or a custom pixel. [M]
- Remove legacy tags after migrating. [M]
- Google Analytics conversions used for free listings and ads need steps to avoid duplicate tracking events. [M]
- Where Shopify's server-side integration and the Google tag both report a purchase, the two are deduplicated before Shopify data is sent to Google Ads for attribution. [M]

Sources: F2298, F2299, F2320, F2371, F2372, F2490

#### The Shopify connection through Data Manager
**Data Manager** is the Google Ads area where you connect outside data sources (such as Shopify) to your account. For Shopify:
- The Google & YouTube app must already be installed before Shopify can be a data source. [M] You need either a linked Google Ads account that is not an MCC manager account, or manual measurement with a custom conversion ID/label or Google tag in the app. [M]
- "Audiences" is the default use case. All Shopify audience list segments are pre-selected and can be unselected; at most 25 lists can be imported at once, and more can come in a later batch. [M] After connecting, Customer Match (using your own customer lists for targeting) is turned on automatically. [M]
- The conversion integration currently supports only purchase conversions, and only purchases driven by the Checkout completed event. [M] Importing purchase data requires conversion measurement to be set up in the app. [M]
- If conversion events are already set up in the app and tagging is updated, the integration starts by itself, with no action needed. [M] When it is enabled, an exclamation mark appears next to the bell icon in Google Ads. [M]
- Changing the conversion action in the app can take up to 12 hours to take effect. [M] To stop Shopify purchase measurement in a linked account, choose Don't measure in linked account for the Checkout completed event. [M] To deactivate the integration, delete the conversion action in the app. [M] Unlinking Google Ads from a store needs access to the Shopify account. [M]
- Manual Data Manager connections can import Customer Match lists from Shopify. Google recommends Data Manager (including manual connections) or the Data Manager API for Customer Match, and advises against the Google Ads API for new integrations. [M]

Sources: F2312, F2313, F2314, F2315, F2316, F2317, F2318, F2319, F2321, F2322, F2323, F2324, F2325, F2326, F2327, F2328, F2329

#### Shopify custom pixels: what is not supported
A **custom pixel** is Shopify's feature for running your own tracking code in an isolated "sandbox" (a restricted environment cut off from the rest of the page). Google's position, as of December 2026:
- Running Google tags, or Google Tag Manager, inside the custom pixel is not a supported implementation, and Google cannot guarantee how the tags behave. [M]
- Google support cannot help troubleshoot or fix data collection problems caused by it. [M]
- Many core Tag Manager features and tags will not work as expected. Preview mode, many trigger types and many variables may not work. [M]
- Events and parameters that depend on signals from outside the sandbox may be lost. [M] Consent handling can differ from how it works when the tag is implemented elsewhere. [M] Tags that change the page itself, such as consent banners and chatbot widgets, may not work. [M]
- Google Ads, Google Analytics and Google tag features that depend on the tag may not work correctly. [M]
- Tag Assistant (Google's tag-checking tool), when run on the main page, cannot see Google tags inside a custom pixel. [M]
- Google Ads shows a Shopify diagnostic when the Google tag runs in a custom pixel, warning of discrepancies or duplicate measurement. Fix it by migrating the tag through the app. To dismiss an alert: Diagnostics tab, 3-dot menu under Tag quality, Dismiss. [M]
- For visitors in the EEA and UK, the cookie banner must be integrated with Shopify's Customer Privacy API so that consent carries to the checkout and thank-you pages. [M]
- The page URL: conversions from third-party integrations such as Shopify or WordPress may not consistently record the webpage URL, and a pixel-only tag implementation can leave the page unknown. [M]
- Google cannot guarantee how checkout and Thank-you page tags deployed outside the app behave. [M]

Common mistakes: leaving a legacy tag plus the app tag both live (double counting); migrating after, not before, the page upgrade; keeping Tag Manager on Shopify instead of moving tags into the app.

Sources: F2308, F2309, F2310, F2311, F2336, F2337, F2341, F2349, F2350, F2351, F2352, F2353, F2356, F2357, F2358, F2359, F2360, F2361, F2365, F2366, F2381, F2382, F2524

#### Other integration notes from the help pages
A built-in WooCommerce integration tracks Sales or Page view conversions. [M] After changing a WordPress theme, the snippet must be added again because header.php may be overwritten. [M] Google Ads limits the number of data integrations per account; remove one to create another. [M] Platform advice on offline sales: when direct conversions cannot be seen right away, agree on leading indicators to track instead. [M]

Sources: F2285, F2303, F2496, F2624

---

### 2.17 Cross-account conversion tracking

**Cross-account conversion tracking** lets a manager account (MCC) own conversion actions that several client accounts beneath it share. Setting it up has four parts. [M]

#### Rules that define how it behaves
- A Google Ads account uses either account-specific conversions or cross-account conversions, never both. Account-specific conversion data stays available after cross-account conversions are turned on. [M]
- Google Ads tags used for manager accounts take priority over account-level tags. This priority does not apply to Google Analytics. [M]
- One global snippet (the shared base tag) can support multiple Google Ads or Google Analytics accounts. [M]
- Conversion names tracked across several accounts must match exactly in spelling and capitalization. [M] Example: "Purchase" in one account and "purchase" in another count as two different actions [I].

Sources: F2409, F2451, F2452, F2453, F2454, F2457

#### Uploading offline conversions with cross-account tracking
- With cross-account conversion tracking, conversions should be uploaded at the manager account level. [M]
- If an ad click went to an account inside an MCC and you upload to the MCC, that inner account must have cross-account conversion tracking enabled. [M]
- Uploads can also be made at manager level without cross-account tracking. [M]
- Conversions uploaded through a client account must instead be uploaded from the manager account, but this applies only to client accounts opted in to manager account-level conversion measurement; other client accounts can still upload directly. [M]
- When uploading through a manager account, the target account must be linked to that manager account. [M] A Salesforce account used with cross-account tracking on an MCC must be linked to that manager account. [M]
- Confirm the events go into the correct MCC or client account IDs for your structure. [M]
- A **GCLID** (Google click ID, the code added to the landing-page URL when someone clicks an ad) is kept by Google Ads for 90 days only, so an upload must arrive inside that window. [M]

Sources: F2404, F2406, F2407, F2408, F2416, F2421, F2447, F2456, F2502

#### Search Ads 360 and Floodlight
Turning on Google Ads auction-time bidding in any conversion-based Search Ads 360 bid strategy shares all related Floodlight conversions with Google Ads. [M] Floodlight data passes to a Google Ads account only after that account accepts the link to Search Ads 360. [M] Steps: an administrative owner of each receiving manager account opens Linked accounts in Google Ads, goes to Link requests in the Search Ads 360 details and clicks Accept for each advertiser. [M] If a manager account does not accept, auction-time bidding cannot be enabled in the Search Ads 360 bid strategy. [M] Linking a manager account to Search Ads 360 needs administrative owner access. [M]

Sources: F2460, F2461, F2462, F2463, F2464, F2465

#### Common mistakes
- Account missing from the list of accounts to link: the user lacks admin access. [M]
- Data looks absent for older dates: it does not fill in retroactively for periods before accounts were linked, so check the comparison date range. [M]
- A converting page must be on the same domain as the ad landing page, or cross-domain tracking is needed. [M]
- A marketplace cannot be linked to a Google Ads manager account (a commerce-media rule). [M]

Sources: F2413, F2423, F2444, F2458

---

### 2.18 Conversion status and signal-health checklist

This section gathers the status labels you will see and builds a first-response checklist. The status meanings come from the help pages; the order of the checklist is my own reasoning from them and is marked [I].

#### Conversion action tracking status
A conversion action's tracking status in Google Ads should read Active. The other states are Misconfigured, Needs attention, Tag inactive and Unverified. [M] A Misconfigured or missing-tag prompt on a new campaign commonly appears when the account has 0 biddable conversions in the last 28 days. [M] After you implement or correct tags, the status can take up to 48 hours to update. [M] The diagnostics dashboard and tracking status need 24 to 48 hours after fixes. [M] A conversion page should be reached only after a conversion is completed. [M]

Sources: F2434, F2537, F2557, F2565, F2566

#### Tag Diagnostics quality statuses
Tag Diagnostics is the Google Ads tool that rates the health of your tags. One page lists five tag quality statuses: excellent, good, needs attention, urgent and no recent data. [M] Another page lists only four (excellent, good, needs attention, urgent). [M] The two pages disagree on the count. To check a flagged page, use Tag Assistant. [M] In Tag Assistant, the Google tags found header shows a green or blue icon when the correct tag ID is present. [M] When troubleshooting with it, conversion labels in the tag must match the labels in the account. [M] For imports from Google Analytics there must be recent google/cpc traffic attributed to the conversions. [M]

Sources: F2491, F2459, F2541, F2551, F2567, F2568

#### Enhanced conversions status and match rate
Enhanced conversions send hashed customer details (SHA256 one-way scrambled) with a conversion to improve matching.
- "No recent data" means the feature recorded nothing in the last 7 days. [M]
- A missing-address-fields alert appears when the setup lacks at least one of country, first name, last name or postal code. [M] An address match key needs first name, last name, postal code and country. [M] Fields your site does not collect must be removed from the script, not left blank. [M]
- Uplift (extra conversions found thanks to the feature) shows for 30 days after the feature starts working, and the uplift percentage shows only when estimated lift is +1% or higher. [M] The uplift card does not appear for Search Ads 360, imported Google Analytics or Floodlight actions, or actions with Misconfigured, Inactive or Needs attention status. [M]
- Encryption before transmission is currently available only for Google Ads tags. [M]
- Match rate (share of sent records Google could match to a signed-in Google user): one help page labels it HIGH above 15% and LOW from 0% to 15%. [M] Another help page uses a finer scale: "Insufficient volume" below 50 valid pings, "No matches" at 0%, "Very low" below 5%, "Low" 6 to 25%, "Average" 26 to 50% and "High" 51 to 100%. [M] The pages use different thresholds and the pages reviewed do not say which surface each applies to. Example: a 12% match rate is LOW on the first scale and Low on the second, but a 20% match rate is HIGH on the first scale and Low on the second [I]. Both tables refresh within 24 hours. [M]
- After sending data, check the server responses for errors. [M] The enhanced conversions assist tool gives step-by-step validation. [M]

Sources: F2478, F2479, F2480, F2481, F2482, F2483, F2497, F2498, F2499, F2500, F2501, F2529, F2553, F2554, F2584, F2585, F2587, F2617, F2618, F2619, F2620, F2621, F2622

#### Offline data quality
The offline diagnostics report grades the share of uploaded rows that are well formed and valid. [M]

| Grade | Rule | Alerts |
|---|---|---|
| Excellent | at least 90% well-formed and valid | none shown |
| Good | 70% to 90% | not stated |
| Needs attention | below 70% | not stated |
| No recent data | no events received in the last 28 days | not stated |

[M] Worked example: you upload 1,000 rows and 850 are valid. 850 / 1,000 = 85%, which falls in Good [I]. Separately, the "Review row errors" alert is Needs attention when more than 25% but less than 75% of rows fail during import. [M] If 300 of 1,000 rows fail (30%), that alert applies [I]. One page names the four grades above and a fifth, Urgent, appears on another page, while a third says "five levels" but lists four. [M] The pages disagree.

Related rules: the first row of an imported file must hold valid column headers, quoted text needs one opening and one closing quotation mark, and a time zone in the Conversion Time column overrides a first-row time zone. [M] When two uploads share a transaction, user and timestamp, only the most recent is reported. [M] Imported conversion statistics take about 3 hours to appear. [M] Upload within 24 hours of the initial tag event when filling in missing user data. [M]

Sources: F2470, F2471, F2484, F2506, F2507, F2508, F2509, F2510, F2511, F2512, F2429, F2531, F2535, F2543, F2545, F2546

#### Consent checks
With "Require additional consent for tag to fire", the tag fires only if all specified consent types are granted when it is triggered. [M] In Tag Assistant's Consent tab, the On-page Update column should read Granted after the banner interaction. [M] With the "Transmit limited advertising data only" option, tags redact cross-site tracking identifiers when consent is denied, which preserves conversion modeling. [M] Offline rows without consent data use the account-level consent defaults. [M] Google counts modeled conversions only when highly confident they resulted from ad interactions, and checks accuracy by holding back part of observed conversions, modeling it and comparing. [M]

Sources: F2437, F2473, F2474, F2475, F2518, F2544

#### Checklist: conversions dropped to zero
Order is [I], built from the facts above.
1. Check the conversion action's tracking status: it must be Active, not Misconfigured, Needs attention, Tag inactive or Unverified. [M] If you just changed tags, wait up to 48 hours before judging. [M]
2. Open Tag Diagnostics and Tag Assistant on the converting page: is the correct tag ID present, and do the conversion labels match the account? [M]
3. Confirm the conversion page is on the same domain as the landing page, or that cross-domain tracking is on. [M]
4. On Shopify, check whether the Google tag runs in a custom pixel or was left unmigrated before the page upgrade. [M]
5. Check consent: did the banner set Granted, and is the tag waiting on a consent type that was denied? [M]
6. For enhanced conversions, look for "No recent data" (7 days) and missing address fields. [M]
7. For offline imports, look at data quality (28 days for no data), file headers and quoting, time zones, and the 90-day GCLID window. [M]
8. In cross-account setups, confirm names match exactly and uploads go to the right manager or client account. [M]
9. Check for duplicates in the other direction: conversions suddenly doubled mean two tags report the same event. [I]
10. Value-based bidding needs a measurement system tracking at least 2 unique, non-zero values, so a flat value signal will not support it. [M]

Sources: F2434, F2459, F2478, F2482, F2491, F2502, F2510, F2518, F2526, F2537, F2565, F2308, F2458, F2475, F2409

## 3. Practitioner evidence

#### Evidence for 2.4
No practitioner sources in the material for this section describe tests of the gateway.

#### Tag diagnostics and lead delivery
Only one practitioner source falls in this section, and it is an opinion without test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| LeadsBridge (vendor of lead-routing tools), blog guide, 2026-09-08 | A broken webhook URL causes errors that lead to rejection of the lead form. | Opinion; the author gives no test data. | No help page found says this. |

Sources: F902

#### Keeping lead data for later upload
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Seer Interactive (agency), article date not recorded | Says Google keeps lead form leads for only 30 days and recommends downloading them every 2 weeks. | Quotes the platform; the 2-week interval is the author's recommendation. | Official pages say leads are stored for 60 days, but the CSV download covers only the last 30 days, so download at least monthly or use a CRM integration. The 2-week habit is a safe margin, not a rule. |

Sources: F1090

#### Enhanced conversions and related data (practitioner reports)
One vendor guide on lead-form ads is the only practitioner source in this part; it repeats platform statements and does not test enhanced conversions itself.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog (a lead-capture tool seller), September 2026 | Google keeps lead form leads for 60 days; CSV download reaches back 30 days; the API up to 60 days [P] | Lead form ads | Not covered by the enhanced conversions pages in this part; platform pages not checked here [P] |
| Same vendor, September 2026 | Customer Match uploads are hashed with SHA-256 by Google before storage [P] | Customer Match | Matches the platform statement that Google hashes unhashed uploads [M] |
| Same vendor, September 2026 | Ads API stops accepting new Customer Match customers on April 1, 2026 [P] | Customer Match API | No platform statement in this part says this |

Sources: F1339, F1340, F1341, F1327

#### Offline conversion import and lead forms (2.9, 2.10)
The practitioner material in this part is one vendor guide on lead forms and one agency note on lead form extensions. These are not about offline import itself; they matter because lead forms generate the leads that are later imported. Treat benchmark numbers as unsourced.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor (lead-generation software), September 2026 | Lead forms run only on Search and Performance Max; Display and Video are no longer supported | Reported by the author | The platform's help pages for lead form assets say Search and Performance Max only; one data-segments page still mentions Video and Display and appears outdated |
| Same vendor, September 2026 | The $50,000 lifetime ad spend requirement for lead forms was removed in July 2026 | Reported by the author, quoting the platform | No platform page was found here that confirms it |
| Same vendor | A campaign-level lead form overrides an account-level one; the account form is used if the campaign form is disapproved | Form attached at account or campaign level | Consistent with the platform |
| Same vendor | On Search, lead forms work only with Responsive Search Ads, not expanded text ads | Search campaigns | Consistent with the platform |
| Same vendor | Cost per lead by industry up to about $131 for Attorneys/Legal and near $27 for Arts & Entertainment | Source not named in the passage; 2026 | No official benchmark; treat as unverified |
| Agency (Seer Interactive), date not shown | Lead form extensions were in beta and needed whitelisting through a Google rep | Older note | Historic; the feature has since changed name and availability |
| Same agency | To test faster, choose campaigns with high mobile or tablet search volume, low mobile conversion rate or high mobile CPA versus desktop; run the test 4–6 weeks | Opinion | No platform guidance on test length |

Sources: F1611, F1612, F1613, F1614, F1615, F1616, F1617, F1673

#### Multi-source conversions and Customer Match connections (2.12)

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor, September 2026 | Average conversion rate of 8.18% in 2026 benchmark data | Source not named; all industries | No official benchmark; unverified |
| Same vendor | New Customer Match connections can only be made through the Data Manager API | Reported by the author | The platform recommends Data Manager (including manual connections, for example from Shopify) or the Data Manager API for Customer Match, and advises against the Google Ads API for new integrations; so "only" is stronger than the official wording |
| Same vendor | Enhanced conversions for leads uploads run through the Data Manager API since 15 June 2026 | Reported by the author | Matches the platform's help pages |

Sources: F1889, F1890, F1891

#### Lead forms and consent
Two practitioner sources fall in these sections, both about lead form assets. Neither gives test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| LeadsBridge blog guide, September 2026 [P] | A privacy policy URL is needed before a lead form can collect user information [P] | Quotes the platform | Consistent with the platform's statements |
| LeadsBridge blog guide, September 2026 [P] | Remarketing to people in the EEA requires consent to use their personal data for ads [P] | Applies in the EEA | Consistent with the EU user consent policy described in 2.13 [M] |
| Seer Interactive (agency) [P] | Google supplies 11 standard lead form questions in the Contact and Work information categories, plus more in detailed categories [P] | Quotes the platform | No official page in this set covers it |
| LeadsBridge blog guide, September 2026 [P] | Phone number verification filters out fake numbers but reduces the total number of leads [P] | Author's view; no test data | No official page covers the trade-off |

Sources: F2227–F2229, F2284

## 4. Field hypotheses (untested)

#### The Google tag and Tag Manager
Claims from AI assistant answers, to be tested rather than relied on.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer (Google advisor) [A] | Enhanced conversions for web needs a Google tag or Tag Manager container on conversion pages that can capture user-provided data fields. | Open a conversion page in Tag Assistant and check whether the enhanced conversions fields are being sent. | The platform's pages support the main point: they say Tag Assistant can check whether the fields are sent. |
| AI assistant answer (Google advisor) [A] | The Google tag gateway works with existing tag IDs or Tag Manager containers without extensive retagging. | Enable the gateway on a test domain and compare tag requests before and after in Tag Assistant or DevTools. | Agrees with a platform page that says a Tag Manager container must be on the site. The platform pages found also describe re-tagging being required for guided or self-service setup, so the claim holds only for some setups; see section 2.4. |

Sources: F399, F400, F438, F439, F620, F682, F683

#### Google tag gateway (AI-assistant answers)
Answers from Google's AI advisor, listed as claims to check, not as rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer [A], date not recorded | Data routed through the gateway is processed in confidential computing and trusted execution environments. | Read the current privacy and setup pages for your destination; confirm in your account whether the data-protection setting shown matches. | Partly supported: help pages say a TEE is on automatically for Google Ads destinations and that gateway users are eligible; two pages still say confidential computing is coming "soon". |
| Google AI advisor answer [A], date not recorded | The gateway offers streamlined workflows for sites on Cloudflare, Google Cloud, Fastly, Akamai or Amazon CloudFront (the answer notes this is not a complete list). | Open the gateway setup screen in Google Tag Manager and see which CDNs it detects. | Partly supported: help pages document Cloudflare, Akamai, Fastly and Google Cloud. No help page found documents Amazon CloudFront. |
| Google AI advisor answer [A], date not recorded | Full server-side Google Tag Manager needs dedicated cloud server instances and ongoing hosting costs. | Price a server container with your cloud host before choosing it over the gateway. | No help page found states this; it is consistent with the fact that the gateway on Google Cloud has no feature fee (only load-balancer usage). |

Sources: F798, F844, F845, F846

#### Modeled conversions and consent (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer [A], date not recorded | When a visitor declines cookie consent, Google tags adjust how they run to respect that choice. | Use a consent-test browser session and Tag Assistant to see which cookies and hits are sent after declining. | Consistent with consent mode behavior covered in section 2.13; official pages say that with analytics_storage denied, first-party analytics cookies are neither read nor written. |
| Google AI advisor answer [A], date not recorded | Modeled conversions appear directly in the Conversions and Conversion value columns of performance reports. | Compare column totals with and without the "observed only" view if available; check totals after 5 days. | Same as the official statement that the Conversions column includes modeled and observed conversions. |

Sources: F714, F911, F1088, F1089

#### AI-assistant answers to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant [A] | The website tag hashes captured data with SHA256 in the browser and sends it for matching | Open a conversion page, check the network request for a long hashed string in the em parameter | Consistent with the platform's pages [M] |
| Google advisor assistant [A] | Enhanced conversions for web needs customer data terms accepted | Check the status shows not "not in use" after acceptance | Consistent with the platform's pages [M] |
| Google advisor assistant [A] | Enhanced conversions for leads needs auto-tagging on and terms accepted | Confirm auto-tagging in account settings and terms status | Terms point is consistent; auto-tagging point not stated in this part's pages |

Sources: F1336, F1337, F1338

#### AI-assistant answers (2.9, 2.11, 2.12)

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor (undated) | Enhanced conversions for leads covers offline sales, closed deals or contracts recorded in a CRM after a web inquiry | Check the Goals > Summary action type and the Data Manager connection for a CRM source | Consistent with the help pages |
| Same | The CRM must record milestone dates, time-zone timestamps and transaction amounts | Check that each exported row has a time zone and a value | Partly supported: the help pages require time zones and describe values but do not list this as a prerequisite |
| Same | Lead forms' tags capture and hash user details, with phone numbers in international format | Inspect the upload results file for phone-format rejections | Consistent with the E.164 rule |
| Same | Conversion modeling starts only after a domain or country grouping reaches 700 ad clicks in seven days | Compare click counts per country domain against modeled conversion reporting | Matches one of the two help-page wordings (700 over 7 days; the other says 100 per day, basic mode only) |
| Same | Smart Bidding uses modeled conversions in real time | Compare reported modeled share with bidding behavior; difficult to test directly | Not directly stated on the help pages found |
| Same (marked unverified) | Legacy session attribute uploads and direct IP conversions are retired and offline imports must go through the Data Manager API | Attempt an upload through the legacy API and note the error | The Data Manager API change from 15 June 2026 is official; the claim about session attributes and IP conversions was not confirmed |

Sources: F1606, F1607, F1608, F1755, F1609, F1756, F1610, F1468, F1875

#### Consent mode behaviour (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer [A] | In basic consent mode, tags stay fully blocked until consent is granted and send no pings | Open the site in a fresh browser, do not touch the banner, and watch network requests in Tag Assistant or the browser tools: no Google requests should appear before the choice | Matches the help pages for the no-data-before-interaction part [M]. The help pages say the block lasts until the visitor interacts with the banner, which includes a denial, not only consent |
| AI assistant answer [A] | In advanced consent mode, tags load dynamically and send cookieless pings to the modeling system | Load the page with defaults denied, then check that consent-state pings appear before any banner click and no cookies are written | Matches the help pages on cookieless pings; the help pages do not say the pings go to a "modeling system" by that name [M] |

Sources: F1895, F1899, F2114, F2115

## 5. What is not known

- No page found says how Smart Bidding weights different primary actions against each other, or which primary conversions are "not reported in the Conversions column" yet still used as a signal.
- The pages shown disagree in detail on whether a removed conversion action can be re-enabled (hidden, archived, re-enableable) or cannot be restored to reports (website conversions); both are stated and not reconciled.
- The button name for creating an action differs between help pages ("+ Create conversion action" and "New conversion action"); the pages do not say whether these are different screens.
- No page found gives a minimum number of conversions needed for Smart Bidding to learn from an action in this part's material.
- The 2-week readjustment and no-move rules come from the hotel-ads help page; no page found states them for other campaign types.
- No platform page found here says what the conversion linker tag actually does or how it stores data; only that it should be present and correctly set up.
- Two help pages state that the Google tag snippet must be pasted on every page of the site, immediately after the opening head tag [M] ([source](https://support.google.com/google-ads/answer/12403447?hl=en), [source](https://support.google.com/google-ads/answer/17231523?hl=en)). Other pages differ in wording on tag placement (between head tags, bottom of header.php in WordPress) and one page says the tag is "not required" on every page; the platform's pages do not reconcile these.
- Only one of the four destination types (Floodlight configuration) is described in the material; the others are not listed.
- A page says users no longer choose between implementation methods because all users migrated to a unified setting; the material does not say which two methods or which product.
- The pages do not state how many containers Tag Manager allows on a site beyond "one per page", nor limits on tags per container.
- How the 11% uplift in signals was measured (which advertisers, which baseline, which period) is not stated.
- The May 2025 page and the Google Cloud page say confidential computing will be on by default "soon"; another page says a TEE is already automatic for Google Ads destinations. No page found says which wording is current.
- Whether Amazon CloudFront has a documented setup is not stated on any help page found.
- Fastly is in beta as of December 2026; the pages found give no end date for the beta.

**Tag diagnostics and coverage (2.5):**

- The pages found do not list every tag-status label shown in the Tag coverage summary, only the filter names.
- The pages found do not say how low on the page a tag must sit before "Tag found too low on page" is raised, and give no explicit fix.
- Which alerts cannot be dismissed is not listed.

**Counting, values and duplicates (2.6):**

- Time limit for adjustments: pages say 54 days on one page and 55 days on others, without explaining the difference. Treat 54 days as the safe limit.
- No page found says how Google decides which duplicate is "first" when two hits with the same transaction ID arrive almost simultaneously.
- The pages found give no figure for how much a duplicate view-through conversion inflates counts, only that a transaction ID does not remove them.
- A page states that if there are no transactions within the last 30 days, store sales reporting switches to reporting based on default value [M] ([source](https://support.google.com/google-ads/answer/15884208?hl=en)), so the "transactions from the last 30 days" condition applies to store sales dynamic conversion value reporting.
- The platform's pages disagree on when the tag diagnostics report appears: about 48 hours on some pages, about 72 hours on others (and "up to 48 hours" with a 72-hour failure threshold on a third). No page found resolves which applies to which setup.
- Whether a phone number can be sent alone: one platform page says it is valid only with an email or full name and address; another says it can be a standalone match key.
- No page found gives a numeric match-rate benchmark or a typical uplift percentage for enhanced conversions for web.
- Two pages describe some click paths: the "Method for measuring offline conversion" dropdown offers three options (user data on my website lead form via Google Tag Manager, Google click identifiers, or lead form user data) [M] ([source](https://support.google.com/google-ads/answer/9838158?hl=en)), and enhanced conversions for leads is turned on in Goals Settings by expanding the drop-down and checking the box, then choosing Google tag or Google Tag Manager [M] ([source](https://support.google.com/google-ads/answer/15479791?hl=en)). The exact menu names for each Tag Manager field are not fully described; no page in this material lists every screen.
- Whether the Customer Match API closure and the lead-form retention figures hold is unverified against platform pages here.
- Google's help pages describe store visit conversions (section 2.11 here, and section 2.9 of [module 10](10-measurement.md)), but the click, impression and visit thresholds for reporting them are not publicly disclosed [M] ([source](https://support.google.com/google-ads/answer/18972558?hl=en)).
- The exact list of date formats and column names for each template: pages refer to a table in the product but the text was not available.
- The number of conversion cycles to wait before switching from offline import to enhanced conversions for leads: one help page says 1–2 cycles or 4 weeks, another says 3 cycles or 4 weeks; the pages disagree.
- A help page states that when using scheduled upload, you should wait 6 hours before re-uploading a conversion whose click is still being processed [M] ([source](https://support.google.com/google-ads/answer/10029210?hl=en)); the 12-hour wait on the other help page is not explained by the facts shown, and no page reconciles them.
- The exact quota in HubSpot imports, and the exact conversion-count thresholds for store sales without uploads, are not stated.
- How long the multi-source beta will last, which accounts have access, and how many additional sources will be supported beyond one.
- Whether the $50,000 lifetime spend requirement for lead forms was lifted: reported only by a vendor.
- Details of Data Manager API limits (rate, file size) are not given in the pages found.
- One Google page states that in advanced consent mode the Google tags load with defaults set to denied, unless configured otherwise [M] ([source](https://support.google.com/google-ads/answer/10000067?hl=en)); another page describes the default as consented unless a choice is made, with regional differences, and the pages do not reconcile which applies when nothing is configured.
- The threshold for consent mode conversion modeling is stated two ways, 700 ad clicks over 7 days per country and domain grouping [M] ([source](https://support.google.com/google-ads/answer/10548233?hl=en)) and 100 clicks per day per country and domain grouping, for basic consent mode only [M] ([source](https://support.google.com/google-ads/answer/12445060)); the pages do not say whether these are one condition, and no page found gives the modeled-conversion share to expect.
- No page found says how long it takes before modeled conversions stop being reported if consent mode is removed.
- Whether the consent mode override and region defaults interact in every combination with Tag Manager templates is not stated.
- A page states that imported Analytics key events are added to Google Ads as conversion actions through Conversions, Create conversion action, Import, Google Analytics properties, Web [M] ([source](https://support.google.com/google-ads/answer/14452452?hl=en)), and another says to set action optimization to Secondary for any conversions imported from Universal Analytics to avoid double counting [M] ([source](https://support.google.com/google-ads/answer/12495138?hl=en)). No step-by-step switching procedure between native tag conversions and imported Analytics key events was found, nor a rule for avoiding double counting when both exist.
- No practitioner test data was found for lead-form phone verification; the claim rests on the author's view.
- Several facts in the Google help pages concern other products (Customer Match connectors, Salesforce, ActiveCampaign, cloud storage ingestion); they are not covered here.
- Which Shopify "critical limitations" apply to stores that missed the 26 August 2026 deadline: the pages found do not say.
- The two match-rate scales (HIGH above 15% versus High from 51%) are not reconciled by the pages found; which interface shows which is not stated.
- The Tag Diagnostics and offline data quality pages disagree on the number and names of statuses (four, five, or including Urgent).
- No platform page found gives the exact maximum number of data integrations per account.

## 6. Check yourself

1. Why does Google Ads treat each conversion action separately, instead of counting all outcomes together?
   **Answer:** It reports and optimizes per action. If a sign-up and a purchase were mixed in one action, the account could not tell them apart, give them different values, or bid toward one while only observing the other.
2. You add a page-view action next to your Purchase action. How do you keep it from pulling bidding off course?
   **Answer:** Set it to Secondary. Secondary actions are recorded for observation only, while only Primary actions are used for bidding optimization.
3. A customer clicks one ad and buys three times in a week at $50 each. What do the Count settings Every and One show, and what is Google's recommended way to avoid double-counting?
   **Answer:** Every shows 3 conversions and $150, One shows 1 conversion and $50. Google's recommended way to avoid double-counting purchases is adding a transaction ID, not changing the Count setting.
4. A customer refreshes the thank-you page after order 10432 for $80, and the tag fires twice with Count set to Every. What is recorded with and without a transaction ID?
   **Answer:** Without one, 2 conversions and $160 are recorded. With the same transaction ID on both hits, the second is treated as a duplicate, leaving 1 conversion and $80.
5. Your tag sends a transaction ID that starts with GG_. What does that tell you?
   **Answer:** It is a temporary Google-generated ID added only when the tag sends none, so your page is not assigning one. Treat it as blank. It cannot be used for adjustments or clear the missing-ID diagnostic.
6. What problem do enhanced conversions solve, and why is the customer data hashed?
   **Answer:** A normal tag relies on a cookie carrying the GCLID, so the tie to the click breaks if the cookie is missing. Enhanced conversions add a second tie by sending first-party data. It is hashed (SHA256) so Google can match it to signed-in accounts without readable personal data being shared.
7. A deal closes 75 days after the click. Can you import it by GCLID, and through enhanced conversions for leads?
   **Answer:** By GCLID, yes, because that limit is 90 days. Through enhanced conversions for leads, no, because that limit is 63 days.
8. What is the difference between basic and advanced consent mode when a visitor never answers the banner?
   **Answer:** In basic mode the tags do not load until the visitor interacts, so nothing is sent. In advanced mode tags load with defaults set to denied and send cookieless pings, which are the raw material for modeling.
9. What do the four consent signals control, and which two does personalized advertising need?
   **Answer:** `ad_storage` and `analytics_storage` cover storage on the device. `ad_user_data` and `ad_personalization` cover sending user data to Google and personalized ads. Personalized advertising needs both `ad_user_data` and `ad_personalization` granted.
10. Your conversions suddenly dropped to zero. What do you check first, and how long should you wait after a fix?
    **Answer:** Start with the conversion action's tracking status, which should read Active rather than Misconfigured, Needs attention, Tag inactive or Unverified. After changing tags, wait up to 48 hours before judging. Then use Tag Diagnostics and Tag Assistant, and check consent, enhanced conversions, offline imports and duplicates.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account levels, permissions and core metrics that conversion actions and tag access sit inside.
- [01 — How delivery works](01-system-model.md): the learning period and auction that depend on the conversion signals set up here.
- [04 — Bidding and budget](04-bidding-budget.md): Smart Bidding optimizes toward the primary conversions and values defined here.
- [07 — Catalog and commerce](07-catalog-commerce.md): purchase tracking, transaction IDs and platform integrations for shops.
- [08 — Leads](08-leads.md): enhanced conversions for leads and CRM imports carry lead quality back to Google.
- [09 — App](09-app.md): app conversion sources and their separation from web actions.
- [10 — Measurement](10-measurement.md): attribution, comparison with Google Analytics and modeled conversions build on these signals.
- [13 — Policy and privacy](13-policy-privacy.md): consent, personal data and customer data rules that limit what you may send.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Hashing rules were incomplete or called unknown: the developer documentation also removes the first plus sign and what follows for Gmail addresses, states that names are trimmed and lowercased, and says state and city are not hashed | 2.7, 5 |
| 2026-12-17 | Gave one figure for the consent mode modelling threshold and stated it as the rule for modelling in general. Google words it two ways (700 ad clicks over 7 days; 100 clicks per day, basic consent mode only); both are now given, with a link to module 10 and the attribution maths page | 2.9, 2.13, 5 |
| 2026-12-17 | Said this knowledge base had no help-page fact on store visits. Google's pages describe them (module 10, section 2.9); only the thresholds are undisclosed | 2.11 |
| 2026-12-16 | Sub-sections 2.5 and 2.6 sat after section 5; moved back into section 2. Their "not known" bullets stay in section 5 under the sub-section name. The move reworded nothing | 2.5, 2.6, 5 |
| 2026-12-16 | Said no help page found describes store visits. Google's pages do; what is not disclosed is the reporting thresholds | 5 |
| 2026-12-16 | Said no page found gives the data threshold for consent mode modelling. It is 700 ad clicks over 7 days per country and domain grouping | 5 |
