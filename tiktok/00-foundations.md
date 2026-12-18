# 00 — Foundations

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-18 (Smart+ Bid Protection thresholds and day rules compared, T-09; bid strategy names, minimum-ROAS rule and bid-change figures, T-08); earlier: 2026-12-05 (6 statements that said something was not known corrected from platform pages)

**Where this sits:** This is the first module in the chain. It sets up the accounts, the three levels of a campaign and the metric vocabulary that every later module assumes.
**Read first:** Nothing. Start here.
**After this you can:**
- Set up the account structure: Business Center, ad account, TikTok account, roles and partners.
- Name each level of a campaign (campaign, ad group, ad) and say what is decided at each.
- Read every core metric with its formula, and say why two reports may not match.
- Work out your break-even ROAS and maximum CPA from your margin.
- Explain the limits that cap or pause spending (budgets, the account spending cap, the ad group quota).

## 1. The idea in plain words

Imagine you want to put a video in front of people on TikTok and pay for it. Before you can do that, you need somewhere to do it. That place is Ads Manager, the tool where you build, run and read your ads. To get into it you need an ad account, which works like a wallet and a filing cabinet: it holds your payment details, your campaigns and your results.

Many companies put their ad accounts inside a bigger shared workspace called a Business Center. It decides who on your team, and which outside agencies, may touch which account. It is optional, but once several people or companies are involved it saves you from managing each account one at a time. The profile your ads appear from is a separate thing again: a TikTok account. The ad account pays and reports. The TikTok account is the face people see.

Inside an ad account, every ad lives in a three-level tree. At the top is the campaign, where you say what you want to achieve. Below it sits the ad group, where you choose who sees the ads, where, when, for how much and with what bidding. At the bottom is the ad, the actual video or image. If you want to test two audiences, you use two ad groups. If you want to test two videos, you use two ads.

Then you tell the system which result to look for, such as a click or a purchase. It learns from examples of people who did that thing, so it needs enough of them, which means enough budget. Finally, you read what happened using a small set of numbers. They all come from the same few ingredients: what you spent, how many times the ad was shown, how many people clicked and how many bought. Learn how those numbers connect and you can see where a weak result comes from: expensive showings, too few clicks or too few buyers after the click. You can also tell whether you are making or losing money.

### Key terms used in this module

- [**Ads Manager**](14-glossary.md#ads-manager): the web tool where you build, run and read advertising on TikTok. The platform describes it through what it contains (for example the Creative library, video editor and Comments Manager), and an ad account is required to enter it. [M]
- [**Business Center**](14-glossary.md#business-center): the management layer above ad accounts, a shared workspace where a company keeps its ad accounts, TikTok accounts and other assets and decides which people and outside companies may use each. It is optional. [M] [I]
- [**ad account**](14-glossary.md#ad-account): the billing and reporting container that holds your campaigns, payment details and results; "the wallet and the filing cabinet" for one advertiser. The platform states only that it is required to enter Ads Manager. [M] [I]
- [**TikTok account**](14-glossary.md#tiktok-account): a profile on the TikTok app that ads can be delivered from (such as in Spark Ads). It is different from an ad account: the ad account pays and reports, the TikTok account is the face the ad shows. [M]
- [**campaign**](14-glossary.md#campaign): the top level of the tree, where you choose the advertising objective and, in some setups, the budget. Once created, only its name and budget can be edited. [M]
- [**ad group**](14-glossary.md#ad-group): the middle level, inside a campaign. It holds optimization location, goal and event, placements, audience targeting, budget and schedule, and bidding. [M]
- [**ad**](14-glossary.md#ad): the bottom level, inside an ad group. It is the creative the person actually sees, and all its settings can be edited after creation. [M] [I]
- [**optimization goal**](14-glossary.md#optimization-goal): the result you ask the delivery system to look for when it decides whom to show your ad and how much to bid for each showing (a click, a purchase, an install, revenue). It is a separate choice from the campaign objective. [I] [M]
- [**impression**](14-glossary.md#impression): one showing of your ad on a screen. The same person can generate many impressions. [I]
- [**reach**](14-glossary.md#reach): the number of unique people who saw the ad at least once. Reach-based metrics cannot be summed across ads. [M] [I]
- [**CPM**](14-glossary.md#cpm): cost per mille, the cost per 1,000 impressions; spend / impressions x 1,000. [I]
- [**click**](14-glossary.md#click): a recorded tap on the ad that counts for the click metric. Which taps count depends on the ad format, which is one reason TikTok and third-party click counts can differ. [M] [I]
- [**CTR**](14-glossary.md#ctr): click-through rate; clicks / impressions. [I]
- [**CPC**](14-glossary.md#cpc): cost per click; spend / clicks. [I]
- [**conversion**](14-glossary.md#conversion): the action you chose to count after someone sees or clicks your ad, such as a purchase, app install or registration. [I]
- [**CVR**](14-glossary.md#cvr): conversion rate; conversions / clicks. Some tools divide by impressions or by link clicks, so check the column definition. [I]
- [**CPA**](14-glossary.md#cpa): cost per action (also cost per result or cost per conversion); spend / conversions, which also equals CPC / CVR. [I]
- [**ROAS**](14-glossary.md#roas): return on ad spend; conversion value / spend. A ROAS of 4.2 means $4.20 of revenue per $1 spent. [I]
- [**budget**](14-glossary.md#budget): the amount you allow the system to spend, per day or over the whole life of an ad group or campaign. The platform lets you set it at campaign level (CBO) or at ad group level. [M]
- [**Pixel**](14-glossary.md#pixel): a small piece of tracking code on your website that reports what visitors do after seeing an ad. It must be transferred into a Business Center before it can be shared from there. [I] [M]
- [**catalog**](14-glossary.md#catalog): a list of the products you sell, used for product ads. It must be in the Business Center before it can be linked to ad accounts. [I] [M]
- [**Smart+**](14-glossary.md#smart-plus): the platform's automated, AI-powered campaign type (for example Smart+ Catalog, Smart+ Web, Smart+ App). It was formerly called Smart Performance Campaign in creator videos. This module covers its learning, creative and bid-protection rules only; Smart+ itself is taught in module 03. [M] [S]
- [**role**](14-glossary.md#role): the level of access a person is given. Center members are Admin (full control) or Standard (only assigned accounts and assets); ad accounts add Admin, Operator and Analyst. [M]
- [**partner**](14-glossary.md#partner): another Business Center (typically an agency or a brand) that you give access to some of your assets, or that gives you access to theirs. [I] [M]

## 2. Mechanics

### 2.1 What TikTok advertising is and the Business Center

TikTok advertising is the buying of paid placements on TikTok, and everything you do to buy them happens inside a set of accounts that the platform links together. Before you learn campaigns, bids or metrics, you need a clear picture of those accounts, because they decide who can spend money, who can see data and who can be blocked. This section explains the accounts, the containers that hold them, and the people who can touch them.

#### Ads Manager and the ad account

[**Ads Manager**](14-glossary.md#ads-manager) is the web tool where you build, run and read advertising on TikTok. The platform's help pages describe it through what it contains rather than in one definition: the Tools menu at the top opens the Creative library, the video editor and Comments Manager [M]. The pages also say that you need an ad account to access Ads Manager at all [M].

An [**ad account**](14-glossary.md#ad-account) is the billing and reporting container that holds your campaigns, your payment details and your results. In plain words, it is "the wallet and the filing cabinet" for one advertiser's ads; the precise statement from the platform is only that it is required to enter Ads Manager [M] [I]. Business Center admins can create an ad account, request access to an existing one, close one, or transfer one's ownership to the Business Center [M]. On the Advertiser accounts tab, admins can filter the list of ad accounts by ownership and by status [M].

#### Business Center

A [**Business Center**](14-glossary.md#business-center) (abbreviated BC) is the management layer above ad accounts. It is a shared workspace in which a company keeps its ad accounts, its TikTok accounts, and the other assets those ad accounts use, and decides which people and which outside companies may use each of them [M] [I]. Without a Business Center, those decisions would have to be made one ad account at a time.

#### Is a Business Center required?

No. An individual user can create an ad account that belongs to no Business Center, and a standalone ad account can later be linked to one [M]. One official feature, Auto balance recharge, even requires a TikTok Manager ad account that is not inside a Business Center [M]. If you link a standalone ad account to a Business Center and you are an admin of that center, the link request is approved automatically; if you are not an admin, the request goes to the center's admins for approval [M]. Admins receive such requests by email, task, inbox notification and a banner, and only an admin can process them [M]. If you work with an account manager, you pick "Create a new Business Center" from the prompt before entering details [M].

Some creator videos present "TikTok user account, Business Center and Ads Manager account" as a required three-part setup. That is stated as a hypothesis in the video section below; the platform's own pages say the Business Center is optional.

Sources: F111, F112, F113, F133, F134, F186, F187, F190, F208, F216, F217, F218, F240

#### The kinds of Business Center

The platform's pages name three kinds. The differences matter because they decide what you can do inside the center.

| Kind | What the help pages say | Who it is for [I] |
|---|---|---|
| Regular Business Center | Cannot create ad accounts, manage payments or access analytics as the Standard kind can [M]. An agency user can be given access to a Regular Business Center only as a Member; Partner access is currently unavailable [M]. It becomes a Standard Business Center after an upgrade via the Verification tab [M]. | A starting state before verification |
| Standard Business Center | Can create ad accounts, manage payments and access analytics [M]. Supports Account Groups [M]. | One company or one brand running its own advertising |
| Enterprise Business Center | Sits above other Business Centers, which are its "child" centers; a number and an arrow beside it show how many centers sit beneath it [M]. It supports sharing assets and managing security across the centers under it [M]. Account Groups cannot be used inside it [M]. | A group of companies, or an agency or holding company, that manages several centers |

An **Account Group** is a bundle of ad accounts that Business Center admins create so that members can be given access to the bundle in one step instead of one ad account at a time [I]. Only admins can create or delete one, manage its ad accounts, add or remove ad accounts, or grant members access to it [M]. Account Groups work only in Standard Business Centers [M].

Enterprise Business Centers come in two flavours: with finance and without finance. "Finance" means the center can manage payments for the centers beneath it; it does this from Payment management under Finance in the Enterprise menu, where you pick the Standard center whose payments you want to manage [M]. The two flavours differ in what they may claim or create:

| Action | Enterprise with finance | Enterprise without finance |
|---|---|---|
| Claim other centers as children | Can claim both types of Enterprise Business Center [M] | Can claim Enterprise centers (with or without finance) and Standard centers [M] |
| Create a new center | Can create new Standard centers on the same legal identity, or a parent Enterprise center without finance [M] | Can only create a parent Enterprise center without finance [M] |

Further rules for building the structure:

1. An Enterprise Business Center must be set up before other centers can be claimed [M].
2. A claim request must be approved by email by the admins of the centers being claimed; if you are already an admin of those centers, it is approved automatically [M].
3. To create a parent Enterprise center without finance, the current center must not already have a parent, and the multi-tier structure must have fewer than 5 tiers [M].
4. The person who creates a new Standard center becomes its admin automatically [M].
5. A Standard center created from an Enterprise center with finance reuses its legal entity details and its verification [M].
6. From an Enterprise center you can search for members and edit their permissions across the Standard centers beneath it; the search can filter by All, Tiers, Partners, Members or Assets [M].
7. Partners can also be used in an Enterprise Business Center [M].

Enterprise sharing covers asset types such as ad accounts, pixels, catalogs and leads; when sharing, you set the permission level for the Standard center by toggling it on [M].

Sources: F29, F41, F68, F69, F70, F71, F72, F79, F80, F81, F82, F83, F84, F86, F93, F127, F128, F129, F154, F177, F178, F179, F180, F181, F184, F211, F213, F278

#### Assets and who owns them

An **asset** is anything a Business Center holds that ads depend on. The table lists the main ones and what the pages say about ownership, sharing and permission.

| Asset | What it is | Ownership and sharing rules [M] |
|---|---|---|
| Ad account | Container for campaigns, payments and results | A Business Center admin can create one, request access to one, or transfer one's ownership into the center. If the center created the ad account, an ad account admin must accept an access request; if an individual user created it without a center, the creator must accept [M]. Admins can remove ad accounts shared by partners at any time [M]. |
| TikTok account | The profile on TikTok that ads can appear from | See "TikTok accounts" below. |
| [**Pixel**](14-glossary.md#pixel) | A small piece of tracking code placed on a website that reports what visitors do after seeing an ad [I] | Must be transferred to the Business Center before it can be shared from there (Assets in the sidebar, then Pixel) [M]. Can be shared with members (with a permission set per member), ad accounts or partners, or given the Custom conversion permission level [M]. A shared Pixel must also be transferred before it can be used for an ad [M]. |
| [**Catalog**](14-glossary.md#catalog) | A list of the products you sell, used for product ads [I] | Only admins create or remove catalogs, assign permissions, and share a catalog with a partner [M]. Catalogs must be in the center before they can be linked to ad accounts, and the ad accounts must be in the same center [M]. After linking, every user who reaches the ad account through that center can use the catalog at once [M]. |
| Custom conversion | A conversion definition you create from tracked events [I] | Must be linked to a Business Center before it can be shared. Each can be shared with at most 10 ad accounts or 10 partner centers at a time. Admins can share with all ad accounts in the same center or with linked partner centers; non-admins can share only with ad accounts they can access and not with partners. A custom conversion shared into your center cannot be re-shared to another partner [M]. |
| Creative Library items | Stored videos and images | Creatives uploaded can be shared to ad accounts or partner centers, in bulk (enter the targets, then Confirm) [M]. Using the Library requires Admin access to the center; deleting creatives from it also requires Admin [M]. |
| Leads | Contact details collected by lead ads | Only an admin can transfer or download leads. After a transfer, leads are available only in the brand's Business Center, and leads transferred to a brand's TikTok Business Account cannot be downloaded from your account [M]. |
| Ad credits | Promotional balance | Credits issued from a Business Center to an Ads Manager account cannot be withdrawn back; this is permanent. Credits issued to Market Scope accounts cannot be assigned to campaigns and are used before any cash or credit balance. View all credits under Promotions, then Rewards [M]. |
| Minis and Mini Dramas | Mini-app assets | "Manage Minis" makes the center the Minis owner, able to share them; "Request access" lets a center use Minis owned by another without changing the owner. Mini Dramas must be added to the center before you set up the campaign [M]. |

Catalog limits: a catalog can have up to 100 Business Center users, each user can manage up to 100 catalogs, and one center can handle up to 2,000 catalogs [M]. Only users who reach the ad account through the same center as the linked catalog can view and use it [M]. Admins can edit, add or remove catalog links at any time, and to unlink a catalog it must currently be linked to at least one ad account [M].

For the Pixel, the pages also record some dated history, now mostly background. From May 16, 2022, third-party cookie data is included in attribution and optimization for standard and developer-mode pixels [M]. Each Pixel initialization loads one dynamic file called events.js, which is 2 kb (as of December 2022) [M]. The Pixel 2.1 upgrade from March 2, 2021 applied automatically with no action needed [M]. From March 14, 2023, Attributed Event reporting moved solely to Ads Manager (select Asset - Event Source ID) and was removed from the Events Manager overview table [M].

Sources: F17, F18, F19, F20, F21, F22, F26, F27, F85, F119, F120, F121, F130, F131, F132, F136, F137, F138, F145, F161, F162, F163, F164, F165, F166, F167, F168, F169, F170, F171, F172, F175, F176, F182, F186, F188, F189, F198, F199, F200, F201, F206, F207, F208, F224, F264, F275, F276, F279, F282, F91

#### TikTok accounts and how they attach to a Business Center

A [**TikTok account**](14-glossary.md#tiktok-account) is a profile on the TikTok app. Ads can be delivered from it (such as in Spark Ads). It is a different thing from an ad account: the ad account pays and reports; the TikTok account is the face the ad shows. A Business Center can link up to 800 TikTok accounts for ad delivery [M].

There are three ways a TikTok account can sit in a Business Center, which the pages call linked for ad delivery, linked for account management, and Organization Account [M]. An **Organization Account** is a verified business account created and owned by the Business Center itself; it is recognized by the "Get login code" option [M]. Creating one requires the center to have passed business verification, and verifying the legal representative is mandatory first [M].

Steps to bring an existing TikTok account in:

1. A Business Center admin (only admins can do this) starts the link from the Business Center, or an admin of at least one center links it in Ads Manager as an ad delivery asset [M].
2. The person logged into the TikTok account scans the QR code in the TikTok app and grants the permissions [M].
3. After authorization, the account appears in the TikTok accounts tab [M]. If you have access to the account and it is not in any center, you can log in to link it yourself (the pages call this method 2) [M].
4. To use the account in ads, an admin links it to the ad accounts, which first requires that it is already linked for ad delivery or account management, or is an Organization Account [M]. Another center can link the same account to its own ad accounts if an admin there follows the same steps [M].

Accounts created through sign-up or organization-owned creation are linked automatically, and whoever creates a new TikTok account through the center becomes its TikTok account admin and can assign permissions to others [M]. A TikTok account can authorize only one Business Center account at a time for LIVE GMV Max, while one center can receive authorization from several TikTok accounts; sending that request needs center admin access [M].

To unlink: an admin clicks View in the Action column for the account [M]; removing a TikTok account from the center revokes all its permissions, advertising and account management included, and needs admin access [M]. From the TikTok app, you tap the Business Center and then Remove Access [M]. Organization Accounts cannot be unlinked or removed, because they are created and owned by the center [M]. If an Organization Account is not in the list, you can still use its username and the verification code from its business platform; login may ask for identity verification by email or phone [M]. TikTok recommends verifying all TikTok accounts to avoid disruption when linking [M].

Sources: F62, F63, F64, F65, F94, F95, F98, F101, F102, F103, F104, F105, F106, F114, F115, F117, F122, F123, F124, F125, F126, F142, F143, F144, F149, F153, F174, F266, F271, F272, F273, F12

#### Members, roles and TikTok account permissions

A [**role**](14-glossary.md#role) is the level of access a person is given. Two basic roles exist at the center level: Admin members have full control of accounts and assets, while Standard members can work only on the accounts and assets assigned to them [M]. A center can have at most 4,000 members [M]. Finance roles also exist: only Admins or members with a finance role can manage payments, and the payment page shows the center's total account balance in real time [M]. Only an admin can change center settings such as the name (pencil icon in the Business Center Information section) or profile image (camera icon); changing the business name connected to the center needs support [M].

Access per TikTok account is a separate setting from the center role. The pages describe these levels:

| Permission on a TikTok account | What it allows [M] |
|---|---|
| Deliver ads | Advertising use only; no broader management rights. If a member is stuck with this, an admin fixes it by changing it to Manage account. |
| Only show as ads (also worded "Show through ads only") | Member cannot switch off the "Only show as ads" setting when creating Spark Ads. |
| Show on TikTok profile and as ads (also worded "Show on TikTok profile and in ads") | Member can switch the "Only show as ads" setting on or off. |
| Operator or Admin (TikTok account role) | Needed to publish content or use Community features; a Standard center member must ask an admin to raise their role. |

To grant access, the TikTok account must first be linked for ad delivery or account management, or be an Organization Account; then, in the Members tab, an admin clicks "Assign a new member" [M]. Only admins can assign account-level or asset-level permissions, ; the center can restrict who may be invited with an email domain allowlist of up to 20 domains, which only admins can create or edit [M]. A removed member loses access to the center and its assigned items; removing a member requires verifying your identity with a code [M]. The platform advises removing users who no longer need access [M].

Sources: F4, F23, F28, F37, F38, F39, F40, F59, F60, F61, F88, F94, F95, F96, F99, F100, F116, F146, F150, F151, F152, F173, F192, F191, F193, F194, F195, F196, F225, F226, F274, F285, F45

#### Partners

A [**partner**](14-glossary.md#partner) is another Business Center (typically an agency or a brand) that you give access to some of your assets, or that gives you access to theirs [I]. When you add a partner, you choose which accounts and assets it can use and set its permissions [M]. Once the partner accepts the invitation, they can view all shared assets in their own center [M].

Rules:

1. Only your own center's admins can assign account or asset permissions to a partner and change them; partner admins cannot [M]. Your center must have an admin before you change a partner's permission [M].
2. A partner keeps seeing shared ad accounts until the access is removed or changed [M].
3. Only admins can remove a partner, at any time, and the removed partner loses access to all assets and accounts previously assigned [M]. The Partner page shows a company list only when partner centers are associated with a parent company, and removing a company immediately ends all mutual access with every center linked to that company [M].
4. An agency Business Center can view historical partnership data only for centers it is currently partnered with [M]. Clients can view but not edit the partnership start date in the Direct Business Center [M]. Agency partnership requests can be processed from the bell icon at the upper right of the center [M].
5. To remove a center's access to an ad account, go in Ads Manager to Tools, Account setup, My account, Permission management, then Remove access [M].

Sources: F3, F47, F48, F49, F60, F92, F135, F139, F140, F141, F183, F185, F202, F203, F204, F205, F210

#### Security settings

[**2-Step Verification**](#security-and-sign-in-settings) means a second proof of identity (a code) in addition to the password. For a Business Center it is optional and turned on when prompted [M]. Only admins can turn it on or off [M]. After it is on, admins or all members (your choice) must use it to access the center [M]. In an Enterprise center you choose one of three options: no one, all members, or only admins of the Standard center; turning it on at Enterprise level applies it to every center beneath [M]. To turn it off, select "No one" under Security [M].

With Data Security Verification on, a verification code is also needed to see advertising data in Ads Manager [M]. Changing your email or phone number requires a code sent to the current one [M]. If you lose access to the email or phone used to create the center, you cannot reset its password [M].

Sources: F1, F2, F29, F44, F54, F155, F156, F227, F228, F229, F280, F281, F286

#### Limits at a glance

| Item | Limit [M] |
|---|---|
| Business Center members | 4,000 |
| TikTok accounts linked for ad delivery | 800 per center |
| Allowlisted email domains | 20 |
| Catalogs per center | 2,000 |
| Business Centers per TikTok for Business user | 30; deactivate one to create another |
| Custom conversion sharing | 10 ad accounts or 10 partner centers at a time |

Using a worked example for the member cap: a center with 3,990 members can add at most 10 more [I].

Sources: F18, F37, F149, F162, F173, F267

#### Common mistakes

1. Treating the Business Center as required, then waiting on it. It is optional; a standalone ad account works, but cannot use the center's shared assets [M] [I].
2. Giving someone Deliver ads and expecting them to manage the account; fix with Manage account [M].
3. Sharing a Pixel before transferring it into the center; the transfer must come first [M].
4. Assuming a partner can be changed by the partner's own admin. Only your center's admins can [M].
5. Forgetting that partners keep access until removed [M].

Sources: F47, F49, F150, F170, F208, F225

### 2.2 Creating and verifying a Business Center

Creating a Business Center takes a few minutes. Verifying it, which means proving to the platform that the business is real, is what decides whether you can keep advertising once spending grows.

#### What you need before you create one

1. A TikTok for Business account must exist first; a Business Center cannot be created without one [M].
2. Business information typed during creation may not be changeable afterwards, so check spelling, legal name and country before saving [M]. Later, changing the business name connected to a center requires contacting support [M].
3. Two-step verification is optional at creation and is switched on when you are prompted [M].
4. The person who creates an additional center becomes its Admin automatically [M].

A center can also be created from inside TikTok Market Scope (a separate market-insight tool) by choosing "Create a new Business Center" [M]. Each TikTok for Business user can create up to 30 centers; to create another after reaching 30, deactivate one [M]. The platform recommends creating new centers under an existing Company so that assets stay consolidated [M].

Sources: F52, F53, F54, F76, F102, F194, F267, F268

#### Why verification matters

Business verification status can affect whether you can post ads at all [M]. Verification becomes required once ad spend reaches a set threshold, measured on the Business Center or on Ads Manager [M]. The About business verification page says the threshold varies by country or region and is stated in the notification; no figure is given in the pages found (see What is not known). A different page (the intellectual property policy page) (April 2026) says you will be asked to verify your business information when you create an ad account [M] (F1378); the pages are not reconciled, so verify at setup rather than waiting for the threshold. [I] The practical consequence [I]: a center that starts small and unverified can later be stopped by the threshold in the middle of a growing campaign, so verifying early removes that risk. Verification also unlocks features: creating an organization-owned TikTok account needs a center that has passed business verification [M], and the platform recommends verifying all TikTok accounts to avoid disruption when linking them to ad accounts [M].

Sources: F250, F251, F271, F272, F1371, F1378

#### What gets verified, and by whom

| Object | Who can verify it | Notes |
|---|---|---|
| Business Center | A Business Center admin | In the Verification tab, an Unverified center is verified by clicking Verify now [M] |
| Ad account owned by a Business Center | The ad account's admin | Done in Ads Manager: Tools, then Account setting [M] |
| Agency Business Center | Only the center's admin | Agencies must verify it [M] |
| Legal representative | The center's admin | Mandatory before creating an Organization Account; accepts a Passport, Driver's license or National ID plus the ID number [M] |

The verification code email must go to the same address you registered with on Ads Manager [M]. After submission the status shows Pending while company information is reviewed, which may take up to two business days (About business verification page, September 2026) [M]; the register-a-business-account page (May 2026) says review typically takes 1 to 5 business days [M]. The pages differ; plan for up to 5 business days. [I] Worked example [I]: a submission sent on a Friday afternoon can legitimately still be pending until the following Tuesday.

Sources: F5, F6, F7, F8, F9, F10, F11, F12, F259, F262, F1372

#### Document rules

| Rule | Detail [M] |
|---|---|
| File size | No more than 10 MB per file |
| File type | JPEG, PNG, PDF or JPG |
| Colour | In color, except documents from the United States, China and Australia |
| Validity | Valid, and not expiring within 30 days of upload |
| Quality | Clearly readable and authentic; third-party watermarks are not accepted |
| Content | Upload an acceptable document and its certificate number; what you type must match the document |
| Age | You must meet the minimum legal age to verify a business in your jurisdiction |

Worked example [I]: if you upload on December 5, 2026, a document that expires on January 3, 2027 (29 days later) fails the 30-day rule, while one expiring on January 10, 2027 passes.

If problems persist after troubleshooting, contact customer support or request an account review [M].

Sources: F252, F253, F254, F255, F256, F257, F258, F260, F261, F263

#### Shared verification

Shared verification lets verified status flow from a center to its TikTok accounts instead of verifying each one separately [I]. Linked TikTok accounts must be attached to the center first, and the center must already show Verified; selected accounts then inherit the verified status [M]. In the other direction, an already verified TikTok account can verify an unverified center from the TikTok app [M].

Sources: F13, F14, F15, F16

#### Upgrade paths

1. Regular to Standard: you need an active Regular center and access to it; fill in the Verification tab and click Upgrade account; it becomes a Standard center [M]. Standard centers can create ad accounts, manage payments and access analytics, which Regular ones cannot [M].
2. Standalone ad account to a center: link it to a chosen center; auto-approved for admins, otherwise sent to admins [M].
3. Standard center to Enterprise structure: see the Enterprise rules in 2.1; a Standard center created from an Enterprise center with finance reuses its verification [M].

Sources: F111, F112, F177, F178, F179, F278, F84

#### Common mistakes

1. Entering business details casually, when they may not be editable later [M].
2. Uploading a document that expires within 30 days or has a watermark [M].
3. Sending the verification code to a different address than the Ads Manager registration [M].
4. Waiting to verify until the threshold is hit [I].

Sources: F5, F53, F251, F255, F257

### 2.3 Ad accounts, limits and linking

An ad account is where campaigns are built, billed and reported. This section covers how ad accounts come into a Business Center, how they leave, how many things one ad account may run, and every kind of link between an ad account and the other assets (TikTok accounts, catalogs, Pixels and so on).

#### Four ways an ad account ends up in a Business Center

1. **Create it inside the Business Center.** Choosing "I am an advertiser" during Business Center setup lets you create the first ad account in the same step. [M] An agency creating an ad account for a client must supply the client company, the new ad account details and the billing details. [M] After a client's first ad account is approved, the verified legal entity certificate can be reused for later ad accounts, and an ad account created with a verified certificate is approved automatically. [M] Ad accounts cannot be created inside a Creator Agency Business Center. [M]
2. **Start from an existing standalone ad account.** Creating a Business Center from an ad account links that ad account to the new Business Center automatically. [M] You need admin access to the ad account first. [M] Linking to a new Business Center creates the Business Center, links the ad account and makes you its admin. [M] Linking a standalone ad account to an already existing Business Center is offered only if the ad account has an account manager. [M] The Business Center then receives a linkage request: approving it adds the ad account to the Business Center's advertiser account list; declining it requires a reason, and the ad account's admins are notified. [M]
3. **Request access to someone else's ad account.** You need the other party's ad account ID (or Business Center ID). [M] The ad account owner gets an email asking to approve. [M] Access to a disapproved ad account cannot be requested. [M] In a media-partnership request you choose Admin or Operator permission; the request is approved automatically only if you are already an Admin of that ad account, otherwise it shows "Request pending". [M] An agency asking for Admin or Operator access must also say whether it is the primary media agency (see 2.4). [M]
4. **Ad account transfer.** Moving ownership of an ad account is available only to certain customers; the platform tells others to ask their representative. [M]

Sources: F328, F323–F325, F451, F343–F346, F361, F362, F389, F403–F405, F418, F419, F393

#### Owning versus having access

An ad account is either *owned by* your Business Center or *shared by a partner*. The ad account list can be filtered by ownership ("Owned by this Business Center", "Owned by partner") and by status (Approved, Not approved, In review, Suspended, Contract has not taken effect, Disabled). [M] Ownership matters for money: to manage an ad account's payment, the Business Center must own it or have taken ownership through ad account transfer. [M]

The two ways of removing an ad account are asymmetric:

| Action | Who may do it | Effect |
|---|---|---|
| Remove a Business Center's access to an ad account | Only the ad account owner [M] | The Business Center owner loses access to the ad account and its permissions [M] |
| Remove an ad account that a partner shared with you | An Admin of the current Business Center [M] | Unlinks all linked assets and ends any media agency partnerships on it [M] |
| Remove a partner's access to an ad account you shared | A Business Center Admin; the account must already be shared with that partner. Click the trash can icon in the Actions column, then Confirm [M] | The partner loses access [I] |

Sources: F394, F395, F396, F401, F402, F368, F369, F365–F367

#### Closing an ad account

Closing is permanent: a closed ad account cannot be recovered. [M] The conditions are that the Business Center owns the ad account, it is approved, it has no overdue bills, and it has had no active campaigns for at least 72 hours. [M] On closing, outstanding payments are charged automatically, unused balance is refunded, and the bank card is disconnected. [M] One page also says any remaining balance moves to the Business Center. [M] The last step is Confirm in the pop-up. [M] A closed account disappears from the list and can be seen only by filtering for the disapproved status. [M]

Money that arrives as ad credits behaves differently: credits issued from the Business Center to an ad account cannot be removed or withdrawn back. [M] To allocate credits you choose the ad account and the amount and click Confirm. [M] Practical consequence: allocate credits only in amounts you are sure that ad account should keep. [I]

Sources: F317–F322, F359, F360

#### Verification and registered country

Verification (proof of the business behind the account) is required when total ad spend on a Business Center, ad account or client company reaches a threshold set per market. [M] Verifying a Business Center verifies its ad accounts, and verifying a client company verifies every ad account under it; once a Business Center is verified its ad accounts inherit the status automatically. [M] Copies of copies are not accepted as verification documents. [M] Clicking View verification info shows "Verified" if the account is already verified. [M] Qualifying documents are added under Account Info in Account Settings, then Documents in the left navigation bar. [M] The registered country of a TikTok for Business account cannot be changed once it is created. [M]

Sources: F296–F298, F521, F522, F443, F397

#### The ad account limit

TikTok limits how many active campaigns, ad groups and ads one ad account can hold. [M] The reason given is performance: running too many ad groups at once can hurt results over time. [M] Each ad account has a base quota of active ad groups, set by its highest monthly spend in the past 12 months. [M] An ad group can contain at most 50 ads, except in Reach and Frequency, Smart Creative or split tests. [M]

When you hit the quota, trying to create another ad group shows a notification; if the message "You can't run more ads" appears, click Check your ad groups to manage ad volume. [M] Ad groups that exceed the allowed number of simultaneously delivering ad groups get a dedicated status (see 2.5). [M]

What to do about it, per the platform: concentrate on existing ad groups and diversify them to reach stable performance, and pause or delete low-spending ad groups when you approach the base quota. [M] Two special cases: dedicated iOS ad groups cannot be deleted, but pausing one releases its quota; and opting out of SKAN reporting (an iOS-specific reporting setting) gives unlimited iOS campaign quota. [M]

Worked example [I]: suppose an ad account's quota is 20 active ad groups (an illustrative number; see "What is not known") and 6 of them spend under 1% of the daily total. Pausing those 6 frees 6 slots and, per the platform's tip, lets the remaining 14 collect more data each.

Common mistake: creating a new ad group for every small idea until the quota blocks launches, instead of retiring the weakest ad groups first. [I]

Sources: F307–F311, F568, F414, F415, F532, F533

#### Link types

"Linking" means connecting an asset to an ad account so that the ad account (and its users) can use it. The table lists each link in the platform's help pages.

| Link | What you need | What it does | What unlinking or unsharing does |
|---|---|---|---|
| TikTok account to ad account (ad delivery) | The ad account must belong to the Business Center, and you need operator or admin access to it [M]; the TikTok account may be refused if it is not a Verified Business Account [M]; for Business Center linking you must be an Admin of the Business Center [M] | The TikTok account can be used for ad delivery in the linked ad accounts, by anyone with access to those ad accounts [M] | The ad account and its members can no longer pick that TikTok account as an identity for new campaigns [M] |
| TikTok account to Business Center | A TikTok account can be linked to up to 800 Business Centers for ad delivery [M] | A linked account shows "Deliver ads" in the Permissions column when ready to connect to an ad account [M] | See 2.4 |
| Catalog to ad account | The catalog must be linked to the same Business Center as the ad account [M]; only Catalog Management permission can link Pixels with catalogs [M] | Every user with access to the ad account can use the catalog without separate permissions [M]. A catalog can be linked to several ad accounts and an ad account can have several catalogs, no limit stated [M] | Unlinking pauses all campaigns that use the catalog and removes access for all users of that ad account [M]. Relinking is possible at any time from the catalog list or the ad account list [M] |
| Pixel to ad account, partner or member | The Pixel must first be transferred from the ad account to the Business Center (you type the Pixel ID in the Transfer Pixel pop-up) before sharing with a member [M]; creating an ad with a shared Pixel needs an admin or operator level account [M] | The Pixel can be shared with an ad account, a partner or a member, or shared through the Custom conversion permission level [M] | Active campaigns using the shared Pixel must be stopped manually first; afterwards the partner's ad account cannot use it for new ads and existing ads using it are paused [M] |
| Custom conversion sharing | An ad account's access to a shared custom conversion cannot exceed the access its Business Center received [M] | Partner ad accounts can use the conversion [M] | Access cannot be revoked, and the conversion cannot be deleted, while an active campaign uses it [M]. Only the owner ad account can delete one, which removes it from every ad account and partner Business Center that had access [M] |
| Primary ad account for TikTok Shop | The primary ad account must be connected to the same Business Center as the TikTok Shop [M] | Ads in Seller Center run through it [I] | Changing the primary ad account does not change the ads in any of your ad accounts [M] |
| Creative Library access | Creative usage is controlled with advertiser-level permissions [M] | Lets an ad account or partner Business Center use library creatives [M] | Click Revoke next to the ad account or partner Business Center in Creative Library [M] |
| Account Group | Granting a member access to an Account Group gives access to every ad account in it [M] | One grant covers many ad accounts [I] | Deleting an Account Group removes its members' access to the ad accounts inside it [M] |
| Mini asset | Client key from the TikTok for Developers account; status becomes Approved after the verification code is entered [M] | Approved Mini assets can be linked to ad accounts [M] | Linked ad accounts can be removed [M] |
| Mobile Measurement Partner (MMP, a third-party app-measurement company) | Most MMPs need admin permission on the ad account to connect cost data [M] | Cost data reaches the MMP [I] | Some MMPs charge an extra paid subscription for the cost integration [M] |
| Facebook ad account (for CPAS, a collaborative ads campaign type) | A Facebook ad account with a valid payment method must exist before creating a CPAS campaign [M] | Required to create the campaign [M] | Not stated |
| LIVE GMV Max authorization | An authorization request on the ad account [M] | When the request succeeds, the ad account may run LIVE GMV Max campaigns [M] | Not stated |
| Lead transfer | Leads from an agency ad account can be transferred to a brand's Business Center [M] | The brand owns the leads [I] | After transfer the agency ad account loses access to those leads but can keep managing campaigns [M] |

Linking through Business Center is the recommended method for TikTok accounts because several users can then use the account for campaign creation under permission control. [M] An organic TikTok account is not needed to run some ads such as Collection Ads. [M] A China-based advertiser creating a new organization-owned TikTok account must pick an operating region other than China, because China is not offered. [M] An account can also be linked or created from the Ads tab using Add Ads Account in TikTok Store Manager. [M]

Plugin integrations (Wix, Haravan, VTEX, Ecwid): if an agency sets up the integration for you, it must use Business Center and needs Admin rights to the connected ad account, catalog and Pixel. [M] Asking an agency for access to your ad account does not give it the Pixel or catalog created by the plugin. [M] A "catalog access error" for catalog-based ads can mean the new ad account was not fully set up. [M] For EU, EEA and Switzerland, an agency payer enters the agency business name at ad account level in Tools and clicks Save. [M]

Common mistakes: unlinking a catalog or unsharing a Pixel while campaigns run (campaigns or ads pause immediately); granting an Account Group when only one ad account was meant; assuming access to an ad account includes the Pixel and catalog. [I]

Sources: F352, F353, F347–F349, F370, F372, F385, F479, F299–F302, F351, F386, F387, F300, F339, F381–F384, F649, F378–F380, F664, F665, F335, F336, F430, F373, F312, F460, F363, F364, F659, F406, F495, F337, F333, F388, F416, F534, F407, F358, F331, F376, F377, F411, F412, F409, F410, F330

### 2.4 Roles, permissions and partners

Permissions in TikTok advertising work in layers. A person first gets a **member role** in the Business Center, then gets **asset-level permissions** on each ad account, TikTok account, catalog or Pixel. A **partner** is another Business Center with which you share assets. Each layer limits what the next can do.

#### Layer 1: Business Center member roles

When adding a member you give them the Admin or Standard role, then optionally add the Finance Manager or Financial Analyst permission on top. [M] Adding a member sends an invitation to the email address you enter. [M] Only an Admin can add and remove members. [M] To delete a member entirely, click the trash can icon and then Confirm. [M] User Settings also lets you revoke a team member's access to TikTok for Business. [M]

The Standard role does nothing with catalogs by default: it can manage catalogs only if given catalog-level permissions, and an Admin's catalog actions also depend on catalog-level permissions. [M] So the member role is a starting point, not the full picture. [I]

Sources: F439, F442, F478, F464, F497, F428

#### Layer 2: Ad account permissions

The three permission levels for an ad account (also the levels available when you share an ad account with a partner) are Admin, Operator and Analyst. [M]

| Capability | Admin | Operator | Analyst |
|---|---|---|---|
| Create and edit ads | Yes | Yes | No |
| View ads and performance | Yes | Yes | Yes |
| Access reports | Yes | Yes | Yes |
| Manage audiences | Yes | Yes | No |
| Manage ad account settings | Yes | No | No |

[M] Which one to give: [I] an analyst-only reporting contractor needs Analyst; a media buyer who builds and edits ads needs Operator; only the person who must change account settings needs Admin. Giving less than Admin also limits damage if a login is compromised. [I]

Other places where the role name matters: creating an ad with a shared Pixel needs an admin or operator level account [M]; downloading leads requires the Debug Tools account check to show Permission Role as Admin [M]; link sharing for ad previews can be toggled by an owner, admin or operator only [M]; a TikTok account role of Analyst only cannot publish content or use some Community features [M]. Assigned members can create Spark Ads (ads that promote a linked TikTok account's posts [I]) on any ad account they can access, limited to the permissions granted. [M]

Sources: F316, F291–F295, F649, F484, F334, F417, F342

#### Layer 3: Asset-level permissions

Asset-level permissions are assigned per asset. The access levels you can assign depend on the asset type. [M] Permissions for several account and asset types can be assigned in one bulk action, and saving may require the admin to verify their identity. [M] To share assets with a partner, choose the account or asset type in the "You've shared" tab and click Share assets. [M]

| Asset | Permission names in the help pages | Notes |
|---|---|---|
| Ad account | Admin, Operator, Analyst | Table above [M] |
| Catalog | Catalog Management, Ad Promotion | Both can use a catalog for ad creation [M]; only Catalog Management can link Pixels with catalogs [M] |
| TikTok account | Manage account; Deliver ads; "Only show as ads"; "Show on TikTok profile and as ads"; Existing posts; Publish and manage new videos | See below |
| Creative Library | Advertiser-level permissions | Controls creative usage [M] |
| Pixel | Shared with an ad account, partner or member, or through the Custom conversion permission level | See 2.3 [M] |

TikTok account permissions in detail:

- To link a TikTok account for account management choose "Manage account" as the permission level. [M]
- To stop members posting to the account's profile assign "Only show as ads"; to allow posting assign "Show on TikTok profile and as ads". [M]
- To deliver Spark Ads, both "Existing posts" and "Publish and manage new videos" must be on. [M]
- The account user must have the latest TikTok app version to grant the sharing permission, and sharing with partners becomes possible only after they grant it. [M] If the TikTok account is a Personal Account the app prompts them to switch to a Business Account. [M]
- The person who controls the TikTok account scans a QR code to approve the link. [M] For a third-party account this is described as the most secure method because no credentials are exchanged. [M] If the TikTok account is already in your Business Center but not yet available to the ad account, use the method that links an account already in the Business Center. [M]

Sources: F455–F457, F454, F428–F430, F300, F468–F471, F440, F441, F480, F371, F356, F357, F355

#### Partners and agency partnerships

To add a partner you need their Business Center ID or ad account ID; adding by ad account ID means choosing the permission level you request. [M] Changing a partner's permission is done from the dropdown on the Partner tab, but the permission can only be upgraded: to downgrade, remove the partner and add them again with the new permission. [M] The Agency Business Center's Partner page notifies agencies of partnerships where they lack necessary ad account access. [M]

A **media agency partnership** is a recorded relationship in which an agency buys media on a client's ad account. The platform recommends that the client owns the ad accounts and grants agencies access to manage them. [M]

Procedure when an agency asks for access (client side):

1. The agency requests Admin or Operator access and confirms whether it is the primary media agency (Yes or No). The default is Yes when a Business Center-level partnership already exists. [M]
2. The ad account admin has 7 days to respond before the request expires; the agency can withdraw a pending request at any time. [M]
3. On the approval page the client clicks Approve or Deny, and the agency's access level updates accordingly. [M]
4. Once approved, the agency is designated the primary media buying agency for the ad account. If another Business Center is already registered, you must select your current media buying agency. [M]

Further rules: a Direct Business Center adding an Agency Business Center (or the reverse) is asked whether to form a partnership at Business Center level. [M] Agencies can manage partnerships at the parent company level. [M] Both agency and client can end a partnership at any time; in the older "legacy" flow you must give a reason before Confirm. [M] Only agencies can edit a partnership start date, in their Agency Business Center, and a start date can be changed successfully only once; a rejected edit shows "Request declined" in the Partnership type column. [M] Historical partnership data exists only for partnerships established from 2026 onwards. [M] In the legacy flow, to grant the agency access you assign either Admin or Operator on the ad account. [M]

Market Scope (an analytics product) is currently available only to a limited number of brands, through an Account Manager. [M] Tell partners before changing their Market Scope permissions to avoid disruption; removing a user from Market Scope takes effect immediately and cannot be undone. [M]

Sources: F389, F390, F427, F290, F303, F431, F332, F404, F465, F453, F466, F467, F473, F474, F340, F341, F489, F433, F432, F499, F461–F463, F488, F420, F350, F458, F475–F477, F483

#### Security and sign-in settings

- 2-Step Verification is turned on under Security with Only admins or All members; requiring it for all members is called best practice. [M]
- The email domain allowlist can apply to only admins or to all members; members already added outside the approved domains can be removed at any time. [M]
- Review roles and permissions regularly so only authorized people reach specific assets, and review account settings and financial activity for unusual signals. [M]
- The Activity log can be filtered by All, User, Account, Asset, Business or Finance. [M]

Sign-in details: User Settings lets you edit email, phone number, password and notification language (chosen under Email Language in Notifications). [M] A phone number can be linked to only one Personal or Business Account but to several Organization Accounts; logging in with a member phone or email lists up to 20 linked Organization Accounts in the TikTok app. [M] An Organization Account cannot be used to log in to a TikTok for Business account, and a TikTok for Business account created from a TikTok account is accessed with that TikTok account's login. [M] If you lose access to the linked email or phone, contact your account manager or the support contact the page calls CST. [M]

Sources: F425, F426, F445, F486, F459, F446, F448, F449, F487, F490, F491, F304, F305, F435, F391, F392, F398

### 2.5 Campaign, ad group and ad levels

Every TikTok ad sits in a three-level tree. The **campaign** ([**campaign**](14-glossary.md#campaign)) is the top container where you choose the advertising objective (what you want to achieve) and, in some setups, the budget. The **ad group** ([**ad group**](14-glossary.md#ad-group)) sits inside a campaign and holds who sees the ads, where, when, for how much and with what bidding. The **ad** ([**ad**](14-glossary.md#ad)) sits inside an ad group and is the creative the person actually sees. Ads in one ad group share similar targeting and budget settings. [M] That sharing is why the split is useful: to test two audiences you need two ad groups, to test two videos you need two ads in one ad group. [I]

#### What is decided at each level

| Level | Decided here | Editable after creation? |
|---|---|---|
| Campaign | The advertising objective, chosen first in the new-campaign flow before Continue [M]; the campaign budget strategy (below) | Only name and budget [M] |
| Ad group | Optimization location, goal and event; placements; audience targeting; budget and schedule; bidding and optimization. Name up to 512 characters; a naming template can be used [M] | Name, audience targeting, budget and schedule, bidding and optimization setting [M] |
| Ad | The creative and its settings [I] | All settings [M] |

Some settings at every level cannot be edited once created. [M] If an edit seems impossible, the fix is usually to copy the object and change the setting in the copy. [I] A campaign is created from the Ads tab by clicking Create Campaign on the chosen ad account. [M] Campaign, ad group and ad IDs appear in the View data tooltip when you hover over the name, and each can be added as a custom column on the matching list. [M]

Global campaigns that target EU countries or territories, the EEA and Switzerland must fill in payer information under the EU Digital Services Act (DSA). [M]

Sources: F621, F620, F619, F622, F627–F629, F631, F634, F651–F653, F630

#### Budget strategy: where the money is set

The **budget** ([**budget**](14-glossary.md#budget)) is the amount you allow the system to spend, per day or over the whole life of an ad group or campaign. The platform's upgraded setup lets you choose where it lives.

| Strategy | Budget set at | Rules |
|---|---|---|
| Campaign budget (CBO, campaign budget optimization: the system divides one budget across ad groups) | Campaign | An ad group's lifetime or daily budget type must match the campaign's strategy [M]. With a daily budget, the goal-based budget increase setting can optionally be enabled [M]. All ad groups must share the same optimization location, goal and event, and bid adjustments apply to all ad groups [M] |
| Ad group budget | Ad group (and optionally campaign) | Lifetime or daily budgets can be set at both levels [M] |

The minimum budget is $50 at campaign level and $20 at ad group level (a help-page figure stated in dollars). [M] The platform describes "No Limit" at campaign level as the simplest setting. [M] If budget runs out: add account balance (for an ad group) or raise the budget; a budget that is reached stops spend even if credits remain, for example a $100 USD budget pauses at $100 even with ad credits left. [M]

How CBO behaves in practice: [M]
- It is normal for most spend to flow to one or two ad groups, because budget goes to the ones predicted to perform better.
- Read metrics at campaign level, not ad group level.
- A new CBO campaign should expect stable performance after 50 results for Installs and 20 for deeper-funnel objectives, and you should wait for another 50 (Installs) or 20 (deeper funnel) conversions after each adjustment.
- An existing ad group in a CBO campaign cannot be copied directly to a new campaign, but can be copied to an existing campaign.

Worked example of a manual CBO split test from the help pages: Cell 1 uses CBO with a $400 campaign budget and 4 ad groups; Cell 2 uses non-CBO with $400 in total, $100 per ad group (4 x $100 = $400 [I]). Both campaigns need otherwise identical settings, run at the same time for at least 7 days with no changes, and you must act quickly if either one's ads are rejected. [M]

Sources: F516–F520, F601, F602, F603, F604, F668, F606–F611, F612–F615

#### Bidding choices set at ad group level

- For conversion campaigns choose Maximum Results to use the full daily budget; for auction campaigns use Target Cost per Result with the suggested bid to control the cost per result. [M]
- With Target Cost per Result, not spending the budget usually means the bid is too low. [M] Worked example [I]: a $10 target cost when conversions are costing about $14 in the auction can leave most of the budget unspent.
- Hybrid Bidding lets you switch between Maximum Results and Target Cost per Result while an ad group spends; before switching from Maximum Results the ad group should have at least 5 conversions and have run at least 3 days. [M]
- Search Campaigns: Maximum Results is the default when the bid field is empty, and deleting the bid on an existing Search Campaign switches it from Target Cost per Result to Maximum Results. [M] Campaign-level edits after a bidding strategy change apply to both new and existing ad groups. [M]
- Do not judge Target Cost per Result campaigns by budget consumption rate; two campaigns can be compared that way only if budget, bid, audience, creatives and start and stop times are exactly the same. [M]
- Dayparting (running ads only in certain hours), which often pauses and resumes an ad group, interferes with learning and can raise CPA and lower delivery. [M]

Sources: F599, F600, F605, F677, F678, F528, F529, F530, F591, F592, F531

#### The learning phase and when to edit

The **learning phase** is the early period in which the system is still working out who responds; the platform says edits during it can affect whether the ad group or campaign passes it. [M] The help pages give different benchmarks by context rather than one rule: 50 conversion events (Smart+ App, Value-Based Optimization for app, which the page calls the main sign of passing) [M]; 50 installs or 20 deeper-funnel results for CBO [M]; over 20 conversions in the first week for a Search Ads web conversion campaign [M]; about 25 results or 7 days for volatility to decline, and 25 conversions for flights shorter than 7 days [M]; about 40 conversions per TikTok Shop for LIVE shopping ads [M]; run at least 7 days (Smart+ App, Smart+ Web, web value-based optimization expects strong indicators after 7 days) [M]. Edit rules by context: [M]

| Context | Rule |
|---|---|
| Any ad group | Editing ad settings in the first three days may affect passing the learning phase |
| Gross Revenue Optimization campaigns (TikTok Shop) | Make no adjustments in the first 3 days; pausing over 24 hours may send it back to learning; for LIVE shopping ads avoid adjustments while live |
| Value-Based Optimization | Pausing for over 24 hours sends it back to learning on restart; after each adjustment wait for another 20 campaign conversions or one day; keep each budget edit within 50 percent |
| Smart+ Web | Edits to bid, audience or creative in the first 7 days may affect learning; afterwards bid can change by up to 15 percent every 2 days; if it regularly spends 90 percent or more of daily budget, raise the budget by up to 30 percent; if it under-spends with viewthrough attribution, turning viewthrough off may increase delivery |
| Smart+ App | Avoid pausing or changing during the run; watch performance for at least 3 days after an edit; relaunch only if suggested edits do not help |

Worked examples [I]: a $100 daily budget with a 90 percent or higher spend rate can go up to $130 (30 percent); a $10.00 bid can move to at most $11.50 per 2 days; a $200 budget can go to at most $300 per edit under the 50 percent rule. To reach 50 conversions within 7 days at an illustrative $20 cost per conversion you need about 50 x $20 = $1,000 of spend, roughly $143 per day, so a budget well under that cannot exit learning in a week.

Why a low budget matters: a budget that is too low limits the system's ability to find the right audience, and a very low budget limits how much the algorithm can explore. [M]

TikTok-run example: in a skincare start-up test from 2022 (as of June 2022), Value-Based Optimization gave 36 percent higher total purchase value and 13 percent higher value per purchase than a Conversion objective campaign. [M] In a Mango study with a Conversion Lift Study (an incrementality test), a Smart+ Catalog campaign (an automated AI-powered campaign type) had 15.8 percent relative lift on Add to Wishlist and 11.9 percent on Complete Payment. [M] These are one-brand results.

Sources: F510, F583, F580, F581, F582, F511, F682, F683, F684, F595, F596, F597, F598, F584, F585, F589, F590, F593, F679, F685, F608, F609, F313, F413, F509, F513, F514, F515, F1334, F1332, F1329, F1018

#### One statement of the thresholds and step sizes
**One statement of the learning-phase thresholds (checked 2026-12-18; the statistics are on the [learning-phase statistics page](maths/learning-phase-stats.md)).** TikTok's pages give result counts by context and no single rule. About 50 conversions in 7 days is the figure for judging and passing in general conversion campaigns (the troubleshooting page, Smart Performance, Smart+ App "up to 50", app value-based optimization, the automotive page) [M]. For a CBO campaign, learning is defined at campaign level; the CBO FAQ page says to expect stable performance after 50 campaign results for Installs and 20 for deeper-funnel objectives, and to wait for another 50 or 20 conversions after each campaign adjustment, while the CBO page itself says to wait at least three days or at least 50 conversions before new adjustments; the two pages word it differently [M]. A Search Ads web conversion campaign aims for over 20 conversions in the first week [M]. About 25 campaign results or 7 days is where volatility usually starts to decline (the Learning Phase page, June 2026), and 25 conversions is the aim for flights shorter than 7 days [M]. About 40 conversions per TikTok Shop is the LIVE shopping figure, with a campaign budget of 40 times the historical average CPA (a page last updated March 2026, which says GMV Max is now the only supported TikTok Shop Ads campaign type, so it may be superseded) [M]; this is not the 40% budget step. The number 10 is stated as a conversion count once, in "enough budget to pass the Learning Phase and get 10 conversions"; the same page gives the budget to reach 50 conversions as 10 times the target CPA [M]. No page says one of these is the rule for every campaign type, and none of the pages read names a "Learning Limited" status; among the pages read, that label is found only on practitioner pages [I]. For a conversion campaign, 50 conversions in 7 days is the figure the most pages state, so use it as the planning figure when no page covers your type [I].

**One statement of the budget step sizes (checked 2026-12-18).** About Budget (July 2026): during learning raise the campaign budget by no more than 40% per adjustment, after learning no more than 30%, and no more often than every two days; it gives no limit for decreases [M]. Budget best practices (August 2026): in a conversion campaign optimized for conversion, no targeting, bid or budget change until it passes learning; after learning keep the budget within 50% of the previous budget; wait at least 2 days between changes [M]. Best practices for bidding strategies (August 2026): for Maximum Results, conversion events only, after learning, raise the ad group budget by at least 20% at a time, which is a minimum step and not a cap [M]. CBO budget adjustments: within 30% of the current daily budget [M]. Value-based optimization for web: within 50% per change [M]. The "at least 20%" (ad group budget, Maximum Results) and "no more than 30%" (campaign budget, About Budget) figures are for different budget levels and are not shown to conflict [I]. The 40% during learning against "no budget change until it passes", and the 30% against the 50% after learning, do differ and no page says which wins [I]. When unsure, use the smaller: no budget change in the first days of a conversion campaign, then no more than 30% per adjustment, no more often than every two days [I].

Sources: F1324, F679, F1325, F584, F1326, F609, F1327, F1328, F1329, F1330, F1331, F1332, F1333, F1334, F1335, F1018, F1336, F1337, F1338, F1339, F1340, F1341, F1342, F1343, F1344, F684, F1345, F1346, F1347

#### Smart+ guidance at campaign level

Minimum creatives: add 4 to 6 creative assets to a Smart+ App campaign and at least 6 to a Smart+ Web campaign; add more to support generating new ads, and upload 2 to 5 videos when raising budget or seeing creative fatigue. [M] TikTok also recommends launching at least one new Smart+ or GMV MAX campaign, whose budget must meet the recommended minimum bid-to-budget ratio. [M] An app with no recent spend should first run a D7 Highest Value campaign for 7 days. [M]

Sources: F586, F588, F594, F680, F566, F567, F681

#### Where Smart+ Bid Protection is calculated

The Smart+ Bid Protection incentive (compensation paid when results cost more than the target) requires a Smart+ campaign, a minimum number of conversions per day (5 in the ad group for Sales and for app installs and retargeting, 2 for lead generation, and 50 active conversions per calendar day for IAA tROAS, pages of August and October 2026), and, for Sales, a day on which the billing ratio is more than 1.2 times the Target Cost per Result bid. [M] It is computed per payout day, meaning every day the campaign is online. [M] The level at which it is computed differs by page: campaign level for Sales and for CBO Smart+ app campaigns, ad group level for non-CBO flows and for App and Lead objectives on the Minis page, and campaign level for IAA D0 and D7 tROAS protection (which needs a bound TikTok SDK and 50 active conversions per calendar day). [M]

A "negative operation" voids that day's payment: pausing or deleting the campaign, all creatives rejected, insufficient balance, risk control or suspension, decreasing campaign or ad group budget or the ad group minimum budget, and (on some pages) manual bid changes, the Minis page naming more than 2 changes. [M] Compared on 2026-12-18 (T-09): the Sales page names manual bid modifications and gives no count; the lead and app installs pages do not list bid changes (the app page says a mid-flight change uses the new, less strict bid); the IAA tROAS page says any bid or targeting change from T to T+3 voids the whole lifecycle and a later one voids that day; GMV Max ROI protection voids a day for raising the target, or lowering it more than once (Product) or adjusting it more than 2 times (LIVE). The counts are not the same across programmes. [M] See [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md). Practical rule: while a bid-protection programme applies, treat budget cuts and bid edits as costly. [I]

Sources: F554, F555, F556, F561, F560, F548, F549, F550, F541, F537–F540, F543, F545–F547, F551–F553, F557–F559, F1364, F1365, F1366, F1367, F1368, F1369, F1370

#### Copying, duplicating and deleting

| Task | Rule |
|---|---|
| Copy an ad group from a CBO campaign | Not directly to a new campaign; to an existing campaign yes [M] |
| Bulk import (Excel-style upload) | You may create as many rows as you want and the guide recommends 500; duplicating a row copies all settings of an existing ad; for new ads from an exported file, remove Campaign, Ad-Group and Ad IDs; in a blank template leave them blank [M] |
| iOS 14.5+ dedicated campaign (a campaign type limited to 1 ad group) | Cannot be copied at campaign level; its ad group copies only into a new campaign, one copy only; an ad can be copied to a new or existing campaign, and to an ad group only an existing one; a non-dedicated ad group copied into one makes 1 copy; copying a dedicated ad group into an existing non-dedicated campaign turns off the dedicated button permanently [M] |
| Delete | Campaigns: a deleted one cannot be restored [M]. Ad group: ⋮ then trash can, permanent [M]. Dedicated campaign deletion also deletes its ad group and ads, and the data history stays [M]. Deleted items still exist but cannot be edited [M] |
| Bulk delete | At most one campaign, 20 ad groups and 50 ads per ad group at a time [M] |
| Reporting on deleted items | Use the Deleted filter in Ad Group Status or Ad Status [M] |

Change logs record changes to the ad account, campaigns, ad groups and ads. Account-level logs open from the Log link under Today's Spends on the Dashboard; campaign and ad logs from the Log link under the name; ad group logs from the 3 dot icon. [M]

Sources: F606, F607, F327, F625, F624, F648, F638–F646, F650, F623, F573, F524–F526, F314, F635, F686, F315, F616–F618

#### Statuses and their meanings

| Status or message | Meaning |
|---|---|
| Active (campaign) | Stays Active even if its ad group is out of budget [M] |
| Not delivering (ad group) | The ad group ran out of budget with no other issues [M] |
| Limited delivery | Only partially delivering and may need action; also shown when ads are rejected in one targeted country and show only in the other [M] |
| Ended | End date passed; no action needed [M] |
| Cancelled | A reservation ad order was cancelled; irreversible, so a new order is needed [M] |
| Deleted | Cannot run; permanent [M] |
| Over the limit status | The account exceeded its allowed number of simultaneously delivering ad groups [M] |
| In review | Creating or editing an ad group triggers review against advertising policies; a rejection after review affects delivery [M] |

Comments: the User comment toggle in Placements advanced settings turns comments off or on for an ad group; TikTok recommends keeping them on. [M]

Sources: F576, F571, F577, F575, F572, F573, F574, F569, F570, F666, F667, F485, F671

#### Other level-specific notes

- Google Analytics (GA) optimization split test: needs a new GA-optimized campaign that is scheduled but not yet delivering; only Web conversion campaigns are supported (not App or omni-channel); the ad group start time should be at least 2 hours after campaign setup; the split test start cannot be later than the earliest ad delivery start; website URL parameters must include utm_id, utm_campaign, utm_medium, utm_content and utm_source=TikTok. [M]
- Search and TopSearch campaigns: start TopSearch with at least 20 relevant keywords; broad match can reach more relevant searches; overly narrow audience or geography can limit delivery. [M] Keywords can be bulk uploaded, campaign and ad group structures cannot. [M]
- Zip code targeting: upload thousands of zip codes per ad group to maximize reach and check the audience estimation tool that the size is targetable. [M]
- Mini Games and Mini Drama campaigns: at least 10 creatives per campaign, video only. [M]
- In an oCPM campaign (optimized cost per mille bidding) there are fewer ways to reach the external landing page, so clicks are more intentional, which is one reason TikTok click counts can differ from third-party counts. [M]

Sources: F654–F658, F660, F661, F374, F673, F669, F670, F662, F663, F626

### 2.6 Optimization goals and events

#### What an optimization goal is and why it changes delivery
An [**optimization goal**](14-glossary.md#optimization-goal) is the result you ask the ad delivery system to look for when it decides which people to show your ad to and how much to bid for each showing. In plain terms: you pick the outcome (a click, a purchase, an app install, a dollar of revenue) and the system tries to find more of that outcome for your budget. [I] The platform's help pages say a new conversion-objective campaign should use an optimization goal other than clicks, so the goal is a separate choice from the campaign objective. [M]

An **event** is a recorded action on your website or in your app, such as a page view, an add to cart or a purchase. Events reach TikTok through the [**Pixel**](14-glossary.md#pixel) (a small piece of tracking code on your website), through the Events API (a server-to-server connection that sends the same events from your own servers), or through an app SDK (software development kit, code inside your app). [I] When the goal is a conversion event, the system can only learn from events it actually receives, so the quality of event setup limits how well the goal can work. [I]

How the choice changes delivery, step by step. [I]
1. The system needs examples of people who completed the event. It has no other way to know what a good result looks like.
2. A goal that happens often (a click) produces examples quickly. A goal that happens rarely (a purchase of a high-priced item) produces examples slowly.
3. A goal that is closer to revenue (a purchase with its value) tells the system more about what you want, but it needs more examples before it works well.

The platform's pages give two numbers about this learning period. CPA (cost per action, defined in 2.7) fluctuates during the learning phase and should become more stable after 50 conversions. [M] Another help page says you need enough budget to pass the Learning Phase and reach 10 conversions. [M] The two pages describe different things (a stable CPA versus a budget big enough to pass the Learning Phase), and the 10 is a budget remark, not a stated count for exiting learning; no page found reconciles them. Treat 50 as the point where cost becomes steadier and as the figure most pages give for passing; see the statement in section 2.5. [I]

Common mistakes: judging a campaign while it is still learning; changing budget, target ROAS or pausing during the learning period (the platform advises avoiding all three for value-based app campaigns). [M]

Sources: F723, F818, F916, F1018

#### Standard events, custom events and the 2021 consolidation
A **standard event** is one of the fixed, named events TikTok defines (for example purchase or add to cart). A **custom event** is one you name yourself. TikTok strongly recommends custom events only when no standard event meets the need (stated in a 2023-05-11 release note). [M] On August 10, 2021 the original 20 standard events were consolidated into 12. [M]

Sources: F760, F766

#### Goals by destination
**Web goals.** The platform lists these web goals with the key metric each is judged by. [M]

| Goal (web) | Key metric | Solution used | Status noted |
|---|---|---|---|
| Grow ROI | ROAS | Web VBO (value-based optimization, see below) | not marked as beta |
| Boost traffic | CPC and CPV | CPC or LPV (landing page view) solutions | not marked as beta |
| Diversified conversion goals | CPA | Web Conversion; Video Shopping Ads | Video Shopping Ads is in beta |
| Retargeting | CPA and ROAS | Video Shopping Ads plus a retarget audience plus Conversion | in beta |

Smart+ Web campaigns need the Pixel and the Events API set up; the help pages also recommend adopting a [**catalog**](14-glossary.md#catalog) (your product feed) for web ads. [M]

**App goals.** As of the platform's availability page: [M]

| App goal | Availability and condition |
|---|---|
| AEO Purchase (app event optimization: optimize for in-app purchases) | generally available on Android and iPhone |
| Value-Based Optimization | generally available on Android only; needs a threshold of Purchase Events |
| Retention Optimization (auto-bid or multi-bid) | generally available; needs a threshold of Retention Events |
| Long-term Retention Optimization | generally available; needs a threshold of Retention Events |

No page found gives the thresholds as numbers.

**Shop and entertainment-app goals.** The Gross Revenue optimization event is available when you create a campaign with the Sales objective. [M] For TikTok mini games and Mini Drama (short serialized video apps) campaigns, the optimization goal defaults to Value; for mini games the ad revenue value is entered in the Select value field. [M] The D0 (day 0, the day of install) Purchase value event is available only for Mini Drama. The D0 Ad revenue value event is available for both Mini Dramas and Drama Series, and you choose Drama Series as the optimization location for Drama Series IAA (apps that earn money from ads shown inside the app) campaigns. [M]

Sources: F721, F722, F726, F727, F728, F729, F731, F747, F748, F749, F777, F857, F858, F859, F860

#### Value-based optimization and its bidding strategies
**Value-Based Optimization (VBO)** asks the system to maximize the total value of conversions (for example revenue) rather than the number of conversions. [I] It needs the purchase value to be sent with each event; the Event Builder can set value, currency, content ID and content type parameters without code. [M] Three bidding strategies are used with it.

| Strategy | What it does | When the platform suggests it |
|---|---|---|
| Highest Value | You enter the budget you plan to spend and the system seeks the most value for it. Daily cost per result may fluctuate with the competitive environment. Default if no Target ROAS is entered. | You want to scale fast, have a flexible KPI, or want to learn what ROAS you can reach. If unsure what bid to set, use it. |
| Target ROAS (tROAS) | You enter a target cost per result and ROAS; actual cost per result or ROAS is controlled around or better than the bid. | You have strict, clear ROAS KPIs. |
| Minimum ROAS | The platform aims for as many opportunities as possible while meeting or exceeding your minimum ROAS. | Web and shop campaigns. It may not spend the full budget, because it optimizes at transaction level, not budget level. |

[M] ROAS (return on ad spend) is revenue divided by spend; see 2.7.

Setting the ROAS bid. Base it on actual ROAS over the last 7 days for the same market and the same optimization goal. [M] One TikTok blog page, published on 26 June 2022 and with no later update date, says to set the Minimum ROAS bid at about 80% of the ROAS calculated from the account's last seven days; the Help Center tips pages (February 2025) give the past-7-day ROAS and no percentage. [M] Worked example: if the last 7 days delivered a ROAS of 3.0, 80% gives a minimum ROAS bid of 2.4. [I] A lower bid lets the system buy more auctions, and a relatively low ROAS bid helps an ad group pass the learning phase faster. [M] If you are unsure which bid to set, use Highest Value (Highest Gross Revenue for shop campaigns). [M]

Run time and inputs. Let VBO and Gross Revenue optimization campaigns run at least seven days before judging results. [M] Set the audience scope neither too broad nor too narrow. [M] For app target ROAS, upload at least 15 videos at the start. [M] Day 7 ROAS (revenue within 7 days of install divided by spend) takes up to 7 days after install to mature, so budget at least 14 days of learning before judging. [M] IAA D7 Target ROAS on iOS requires the TikTok SDK for iOS. [M]

For mini games and Mini Drama, the IAP (in-app purchase) Day 0 value-based campaign type supports Target ROAS or Highest Value. Entering a Target Day 0 ROAS bid selects Target ROAS; with no value, Highest Value applies. Target ROAS (Day 0) steers toward a set day-0 ROAS goal, while Highest Value (Day 0) keeps daily spending full and consistent to maximize D0 ROAS. [M]

**One statement of the bid strategy names and bid-change figures (checked 2026-12-18).** TikTok's pages name the strategies differently by date. The Available bidding strategies page (September 2026) lists two, Target cost per result and Maximum Results, and mentions Maximum Delivery in its Maximum results note; the glossary (November 2025) and the developer field `bid_type` use Cost Cap and Maximum Delivery for what read as the same two settings, so treat them as an older and a newer name. No page says "renamed" [M] [I]. Bid Cap is defined in the glossary (November 2025) and named for the Click goal of app install campaigns (July 2025). The 2026 strategy pages read do not name it and the API has only `BID_TYPE_CUSTOM` and `BID_TYPE_NO_BID`; no page says Bid Cap was removed, no 2026 page read covers the Click goal of app install, and Ads Manager was not read [M]. Lowest Cost and Highest Volume appear on pages without a definition, and no page read says they equal Maximum Results [M]. Stabilized CPA Delivery is a limited-availability mode of Maximum Results, not a separate strategy [M]. The Minimum ROAS bid: Help Center pages (February 2025) say to base it on the actual ROAS of the past 7 days; "about 80% of that" is from one blog page published on 26 June 2022 [M]. Bid changes: for app event optimization no more than 10% during learning and never over 50% (August 2026); for Smart+ Web up to 15% every 2 days after the first 7 days (April 2025); for Gross Revenue no more than 20% every 2 days after 3 days (February 2025); for Target Cost per Result with low budget use, raise the bid by at least 20% (August 2026), which is a minimum step and not a cap; for web VBO keep each budget edit within 50% and wait for another 20 campaign conversions or one day after each change (February 2025), and the Budget best practices page (August 2026) says within 50% of the previous budget after learning [M]. The auction pages also say not to raise a bid during the day above 5 times the bid at the start of the day, and to keep the ad group daily budget at least 20 times the bid (August 2026) [M]. These limits belong to different campaign types and no page reconciles them; when unsure use the smaller figure [I]. Full table and the toy arithmetic: [maths of each bid strategy](maths/bid-strategies.md).

Sources: F1348, F1349, F1350, F1351, F1352, F1353, F1354, F1355, F1356, F1357, F1358, F596, F1359, F775, F1360, F1361, F684, F1339, F1362, F1363

Sources: F704, F705, F725, F730, F733, F775, F804, F807, F808, F838, F839, F850, F851, F853, F855, F856, F866, F867, F894, F895, F896, F897, F920, F921, F922, F923, F924, F708

#### What the platform reports about value-based results
These are platform-published case results from 2022-06-26 for one-week tests; they are advertiser selections chosen by the platform, not a controlled study of all accounts. [M]

| Advertiser type | Comparison | Reported result |
|---|---|---|
| Indonesian online loan company | VBO with Highest Value vs App Event Optimization | CPA 45% cheaper, 114% more purchases, ROAS 72% higher |
| Personalized skincare start-up | VBO with Highest Value vs Conversion objective | CPA 17% cheaper, ROAS 35% higher |
| Gaming brand, several countries | VBO (two bidding strategies, including Minimum ROAS) vs App Event Optimization | 129% higher value per purchase, ROAS 67% higher |

Sources: F798, F799, F800, F801, F802, F803

#### Setting up and checking events
- **Event Builder** can suggest events and parameters from the information on a web page and set value, currency, content ID and content type without code. [M]
- **Pixel Sharing** became available in all Business Centers on September 27, 2022. [M]
- **Custom conversion sharing** works for web events from the Pixel, Events API or Image Pixel, not app events. Open Events Manager and select custom conversions; once assigned, the shared conversion can be chosen as the optimization event by eligible ad accounts, but recipients cannot see the source Pixel's history or use its other events. [M]
- **Diagnostics.** Pixel Diagnostics for each event appeared in the Test Event tab on January 20, 2021 and later moved to its own tab (2021-05-20); a Change Log in the pixel details page shows earlier changes (2021-09-02); Events Manager Diagnostics can test an Events API setup (2021-12-09). [M]
- **Pixel behavior.** By default the Pixel now counts a pageview each time the URL changes in a single page application (2024-06-27). After the March 2, 2021 upgrade a PageView fires whenever a page loads. The Pixel also collects landing page information such as metadata and button clicks (2023-07-06). [M]
- **Google Analytics (GA) split test.** The GA property and its Pixel must both receive Purchase events, a one-to-one mapping is recommended, and mid-test changes should be avoided. [M]
- **Installing a new Pixel** is recommended during store-platform setup (stated for Amazon Buy with Prime and for Haravan). [M]
- **Older code.** Pixel 2.0 code keeps working if you do not update it (2020-12-07). [M]

Reporting-side release notes: Complete Payment ROAS shows two decimals for all advertisers from the week of January 4 (2020-12-28); twelve more currencies were added for value and ROAS measurement from August 20, 2021 (BHD, CZK, HUF, KHR, KWD, MAD, OMR, PHP, QAR, RON, UAH, ZAR); to see Attributed Event reporting, uncheck Cost, Impressions and Clicks (2023-03-14). [M]

Sources: F708, F732, F733, F738, F739, F740, F746, F750, F751, F752, F753, F758, F759, F762, F763, F765, F767, F768, F769, F773, F910, F911, F912, F1041

### 2.7 Core metrics and formulas

No platform help page found in the sources states the arithmetic definitions of the basic metrics below as formulas. The formulas here are the standard ratios behind the metric names and are marked [I] (our explanation); the platform's own wording is cited where a page gives it.

#### One worked set of numbers
Every formula in this section uses the same campaign, so you can see how the metrics relate. All figures are invented for teaching. [I]

| Quantity | Value |
|---|---|
| Spend (cost) | $1,000 |
| Impressions | 200,000 [I] |
| Reach (unique people) | 80,000 [I] |
| Clicks | 3,000 [I] |
| Conversions (purchases) | 60 |
| Conversion value (revenue) | $4,200 [I] |

#### Impression, reach, frequency, CPM and cost per 1,000 reached
- An [**impression**](14-glossary.md#impression) is one showing of your ad on a screen. Counting rule: the same person can generate many impressions. [I]
- [**Reach**](14-glossary.md#reach) is the number of unique people who saw the ad at least once. The platform classes Reach, Frequency, Cost per 1,000 people reached, Average Watch Time per Person and LIVE Unique Views as Reach-based metrics. [M] **Frequency** is impressions divided by reach: 200,000 / 80,000 = 2.5 showings per person. [I]
- [**CPM**](14-glossary.md#cpm) (cost per mille, cost per 1,000 impressions) = spend / impressions x 1,000 = $1,000 / 200,000 x 1,000 = $5.00. [I]
- **Cost per 1,000 people reached** is the average cost to reach 1,000 unique users. [M] = $1,000 / 80,000 x 1,000 = $12.50. [I] It is higher than CPM whenever frequency is above 1, because the same spend buys repeated showings to the same people. [I]

Common mistake: comparing a CPM with a cost per 1,000 reached; they use different denominators. [I]

Sources: F861, F930, F931

#### Click, CTR and CPC
- A [**click**](14-glossary.md#click) is a recorded tap on the ad that counts for the click metric. Which taps count depends on the ad format; the platform says that for non-Spark in-feed video ads all clicks take people to the brand's external landing page. [M] This is one reason click counts differ between TikTok and third-party tools. [I]
- [**CTR**](14-glossary.md#ctr) (click-through rate) = clicks / impressions = 3,000 / 200,000 = 1.5%. [I]
- [**CPC**](14-glossary.md#cpc) (cost per click) = spend / clicks = $1,000 / 3,000 = $0.33. [I]
- Link between them: CPM = CPC x CTR x 1,000 = $0.333 x 0.015 x 1,000 = $5.00, matching the CPM above. [I] So a lower CTR at the same CPM means a higher CPC. [I]

Decision it drives: a falling CTR over two days is one of the signs of campaign fatigue the platform lists (see the fatigue part below). [M]

Sources: F734, F872

#### Conversion, CVR, CPA and ROAS
- A [**conversion**](14-glossary.md#conversion) is the action you chose to count after someone sees or clicks your ad, such as a purchase, app install or registration. [I] The platform describes CPA as paying only for specific actions, such as an app download or account registration, taken after people see your ads. [M] Its attribution metrics show actions people take after watching your ads. [M]
- [**CVR**](14-glossary.md#cvr) (conversion rate) = conversions / clicks = 60 / 3,000 = 2.0%. [I] Some tools divide by impressions or by link clicks; check the column definition before comparing. [I]
- [**CPA**](14-glossary.md#cpa) (cost per action, also called cost per result or cost per conversion) = spend / conversions = $1,000 / 60 = $16.67. [I] Link: CPA = CPC / CVR = $0.333 / 0.02 = $16.67. [I]
- [**ROAS**](14-glossary.md#roas) (return on ad spend) = conversion value / spend = $4,200 / $1,000 = 4.2, meaning $4.20 of revenue per $1 spent. [I] Link: ROAS = average order value x CVR / CPC; average order value is $4,200 / 60 = $70, so $70 x 0.02 / $0.333 = 4.2. [I]
- Website and app purchases, CVR, CPA and ROAS can be viewed in Ads Manager (stated for Smart Catalog Ads). [M]
- Minimum ROAS is also a bidding input: the floor ROAS the platform must meet or beat (see 2.6). [M]

Reading the chain: spend per 1,000 impressions (CPM) becomes cost per click through CTR, cost per conversion through CVR, and revenue per dollar through order value. A weak CPA therefore comes from one of three places: expensive impressions (CPM), few clicks (CTR) or few purchases after the click (CVR). [I]

Sources: F807, F817, F829, F845

#### Net Cost (Delayed): spend excluding credits
**Net Cost (Delayed)** is campaign spend excluding ad credits or coupons, reported with a delay of up to 11 hours. [M] Until it is populated the report shows 0. [M] It is available under the Sales (Product Sales) campaign objective, data is populated only for dates after September 1, 2023, and you add it through Custom Columns in Ads Manager. [M]

Worked example from the platform: with a $1,000 cash budget, a Net Cost (Delayed) of $900 leaves $100. [M] In our data set, if $200 of the $1,000 spend was paid with ad credits, Net Cost (Delayed) would be $800. [I] Advertisers can use it to decide whether to extend a campaign or move the remaining budget. [M]

Sources: F898, F899, F900, F904, F905, F906, F907, F908, F909

#### Why metrics may not add up
1. **Reach-based metrics cannot be summed.** They count unique people or actions, so the same person reached by two ads is one person in the campaign total. Ads Manager removes duplicates when it totals them, called deduplication. [M] Example: ad A reaches 50,000 people, ad B reaches 40,000, and 10,000 saw both; the campaign reach is 80,000, not 90,000. [I] Use the Total of field on the Campaign page for an accurate total of selected metrics. [M]
2. **Audience dimensions.** When totals are counted for Interest, Behavior or Audience dimensions, users are de-duplicated. [M]
3. **In-development metrics** may have changed definition, so do not compare them quarter over quarter or year over year; use them as a directional guide only. [M]
4. **Third-party metrics** follow the partner's collection method and latency; ask the partner. [M]
5. **Beta features** may be incomplete or flawed, may make metrics and reporting inaccurate, and may be discontinued at any time. [M]
6. **Seller Center versus Ads Manager.** Ads Manager can show metrics for multiple shops connected to one ad account, and the Seller Center Livestream report includes Promote Live metrics, so totals can differ. [M]
7. **Delay.** Delayed conversion postbacks mean a bidding ratio (real CPA divided by bid value) should be reviewed only after at least 7 days. [M] Day 7 ROAS needs up to 7 days to mature. [M]

Sources: F873, F921, F929, F930, F932, F933, F934, F935, F936, F937, F938, F840

#### Where metrics appear in Ads Manager
| Need | Where, as the platform describes it |
|---|---|
| Recommended metrics (extra suggested columns, rolled out gradually so some accounts or regions may not see them) | Reporting table; turn all off via Customize columns, Recommended Columns toggle Off. Saving a template turns active recommended metrics into regular columns that stop updating automatically. Recommended metrics visible at export are included in the file. |
| App conversion metrics | Custom Columns, under Conversions, click App (also "Conversions, App") |
| iOS real-time metrics | conversions, cost per conversion, CVR, results and their by-conversion-time versions |
| Mini game metrics | Custom Columns, under Conversions, click TikTok |
| Creative asset metrics for shop campaigns | Seller Center, Data Compass, Livestream & Video, Video, Video Details; Video Revenue and Orders per asset for a Product GMV Max campaign; Export for per-product filtering |
| Search keyword metrics | only for keywords chosen through Keyword expansion; keyword impression projections are historical estimates for reference only; Impression Share may be shown only for eligible Search Ads and TopSearch campaigns |
| 6-second focused views | plays of at least 6 seconds, full plays under 6 seconds, or plays with an engagement in the first 6 seconds |

[M]

Sources: F709, F710, F711, F712, F820, F821, F822, F837, F889, F890, F891, F892, F893, F903, F913, F1014

#### Using CPA and ROAS to size budgets and bids
The platform ties starting budgets to CPA because a budget must be large enough to produce enough conversions to learn from. [M] A common thread is 10 conversions' worth of budget: ad group daily budget = target CPA x 10 conversions. [M] Worked example: with the CPA of $16.67 from the data set as the target, 10 x $16.67 = about $167 per day; for a 14-day lifetime budget, $167 x 14 = about $2,334. [I]

| Situation | Platform guidance |
|---|---|
| VBO ad group (web) | Start at 10 x CPA; for Complete Payment, daily 10 x target CPA, lifetime = that x campaign days. If CPA is above US$100, use another method such as the previous campaign's CPA as benchmark. |
| Gross Revenue optimization (shop) | Daily at least 10 x target Purchase CPA; lifetime = target CPA x 10 x days; if target CPA is too high, match business-as-usual ad groups. |
| Lead Generation, Smart+ App Maximum Results | At least 10 x CPA per ad group (expected CPA for Lead Generation, historical CPA for Maximum Results). |
| Smart+ App Target Cost per Result | Daily budget above 3 x usual daily budget or at least 30 x target CPA; use the last 7 days' CPA as the target (also for Android). |
| Smart+ Web | Start with at least 10 x historical CPA; ideally 30 x, never below 10 x. |
| App VBO, target ROAS | More than 30 x historical CPA or more than 3 x historical average campaign budget; IAP VBO: 30 x CPA or 3 x the Highest Value campaign budget; IAA VBO: at least 300 x CPI (cost per install). |
| GA split test | Daily per ad group at least 10 x average GA CPA of the last 7 days. |

[M] Switching bid strategy: when moving to Target Cost per Result set the bid to the average CPA achieved in the past 3 days under Maximum Results; a higher budget is then allowed because delivery is steered toward your target CPA. Moving to Maximum Results (no bid, seeks the most actions the budget supports), set the budget to what you are willing to spend. [M] Leaving the cost cap per click or Target CPA field blank in Search applies Maximum Results. [M]

Changing budgets: after 3 days make at most one change every 2 days, with budget or bid moving no more than 20% each time (Gross Revenue guidance). [M] Increase budget gradually once ROAS meets expectations. [M] To unlock spend, raise the CPA bid, lower the Minimum ROAS bid, or switch to Maximum Results. [M] An unreasonably high budget with the Lowest Cost or Highest Value strategy leads to high CPA and low ROAS. [M] When running CBO (campaign budget optimization, a budget set at campaign level), judge campaign-level metrics such as budget consumption rate and day-over-day CPA change. [M]

Sources: F805, F806, F816, F852, F862, F863, F864, F865, F868, F869, F870, F875, F878, F879, F881, F882, F886, F914, F915, F917, F918, F925, F926, F927, F928, F980, F986, F1044

#### Fatigue, rules and recommendations
- Signs of fatigue (Smart+ App guidance): a CPA 2 times the campaign CPA, or a ROAS 2 times lower than business as usual, is a strong sign; a CTR or CVR falling over the past 2 days is another. [M] Without refreshing creatives, delivery is impacted and CPA rises. [M]
- Automated rules the platform shows as examples: an AND rule that notifies you when Total Cost per object is above 100 USD and CPA over the last 3 days is above 10; turn off when lifetime CPA is above X and lifetime conversions are above 0; increase the daily budget by Y% when yesterday's CPA is below X and yesterday's conversions are above 0; turn off when lifetime cost is above X and lifetime CVR is below Y. For CPA control and no-conversion situations, add rule 2 when using rule 1. [M]
- Account recommendations: pause campaigns, ad groups or ads that consistently underperform your goals; raise Target CPA spend share to 30 percent for precise control over ad spend; create a Smart+ Target Cost per Result campaign once performance is stable and the desired CPA has been hit for several days. [M] Reviewing the mix of Target Cost per Result against highest-volume campaigns, compare spend, real CPA, conversion volume and bidding ratio. [M]
- TikTok-funded 2024 tests reported that advertisers who implemented account optimizations saw an average 28% lower cost per action. [M]

Sources: F814, F819, F842, F843, F844, F846, F847, F848, F849, F871, F872, F874, F978

#### Smart+ Bid Protection: ad credits that depend on CPA and ROAS
**Bid protection** is an incentive in which TikTok returns ad credit when your actual cost per result is worse than the bid you set. [M] It applies to specific campaign types, and the platform notes it may not be available to every account yet. [M]

| Product | Conditions | Credit formula | Platform example |
|---|---|---|---|
| Smart+ Sales - Web | Sales - Web objective; Target Cost per Result or MinROAS bidding | budget consumed minus bid x 1.2 x conversions | $10 bid, $500 spent, 25 conversions: billing ratio 2, credit $200 |
| Smart+ App Promotion (Installs or Retargeting) | Target Cost per Result ad groups eligible when the daily billing ratio is above 1.2 | CPA: same pattern, $10 bid, $500, 25 conversions gives $200. ROAS: spend minus expected spend, where expected spend = conversion value / ROAS bid, when billing ratio above 1.2 | 0.8 lowest ROAS bid, $60 value, $100 spend: expected spend $75, credit $25 |
| IAA target ROAS (D0 and D7) | Bidding strategy IAA target ROAS; billing ratio above 1.2 x target spend based on daily minimum ROAS bid; coverage for every day after first qualifying impression; full-lifecycle protection needs the app bound to the TikTok SDK (binding needs IAA event callbacks received in the last 7 days on at least 4 consecutive days with all required parameters); without SDK binding D0 gets only cold-start protection; full-lifecycle compensation currently works only for CBO campaigns | actual spend minus 1.2 x expected spend | same inputs: expected spend $75, credit $10 |

[M] Reading the arithmetic. In the Sales example the billing ratio is spend / (bid x conversions) = $500 / ($10 x 25) = 2, and the credit is $500 - ($10 x 1.2 x 25) = $200. [I] In the IAA example, $100 - 1.2 x $75 = $10. [I] In the app ROAS example, $100 - $75 = $25, and $100 / $75 is about 1.33 (the page rounds it to 1.3). [I] If actual ROAS is below the target, TikTok covers the extra cost beyond what the minimum ROAS needed. [M]

If you change the bid mid-flight the rule differs by product. For Smart+ App Promotion the new, less strict bid applies (raising a CPA bid from $10 to $20 applies $20); for IAA tROAS the higher bid applies. [M] The two ROAS credit formulas (with and without the 1.2 factor) are given by different pages and are not reconciled by any page found.

Sources: F714, F715, F717, F718, F719, F720, F823, F824, F825, F826, F827, F828, F830, F831, F832, F833, F834, F835, F836, F981, F1004, F1005, F1006, F1007, F1008, F1009

### 2.8 Benchmarks and unit economics

A **benchmark** is a typical value of a metric across many advertisers, used to judge whether yours is unusually high or low. [I] The platform's own pages in the sources publish no cross-industry CPM, CTR, CPC, CVR, CPA or ROAS benchmarks. All industry figures below come from vendors and sit in the Evidence block, dated and labelled; this part explains how to use them and how to work out your own break-even point. [I]

#### Gross margin, break-even ROAS and maximum CPA (our arithmetic)
These steps are our own arithmetic, not platform statements. [I]
1. **Gross margin** is the share of each sale you keep after product and shipping costs: (price - product cost - shipping) / price. Example: a $70 order that costs $42 to make and ship leaves $28, a margin of 40%.
2. **Break-even ROAS** = 1 / gross margin. At 40% margin: 1 / 0.40 = 2.5. Below 2.5 each $1 of ads loses money on the first sale; above it makes money.
3. **Maximum CPA at break-even** = price x margin = $70 x 0.40 = $28. Spending more than $28 to win one $70 order loses money.
4. **Profit check on the worked campaign from 2.7:** revenue $4,200 x 40% = $1,680 gross profit, minus $1,000 spend = $680 profit. ROAS 4.2 is above the break-even 2.5, and CPA $16.67 is below the $28 ceiling, so both tests agree. Not included: returns, fees, overhead, and customer value after the first purchase.

Common mistakes: using revenue instead of margin (a ROAS of 2 looks fine until the margin is 40%); judging a campaign still inside the learning phase (see 2.6); comparing your ROAS to a benchmark computed with a different attribution window. [I]

Sources: (own arithmetic)

#### Case results the platform publishes
These are platform-published advertiser case studies, selected by the platform; they show what is possible, not what is typical. [M]

| Case | Setup | Reported result |
|---|---|---|
| Leroy Merlin Spain | Smart+ Catalogue campaign vs manual campaigns, controlled test | ROAS +60%, CPA -30%, conversion rate +10%, CTR 4 times higher; a separate marketing mix modeling study showed TikTok ROAS +16% |
| Mango | Smart+ Catalog vs Catalog Ads (VSA), 7-day post-click attribution | ROAS +57%, CPA -35%; adding native creatives (more than eight creator videos) cut CPA 13% and raised ROAS 10% |

The Mango Creator Package supplied eight ad-hoc videos made with a mix of mid-tier and micro creators. [M] TikTok-funded 2024 tests reported an average 28% lower cost per action for advertisers who implemented account optimizations (see 2.7). [M]

Sources: F809, F810, F811, F812, F813, F977, F978

### 2.9 Spend limits and ad account budget caps

Three different limits exist and are often confused. A **campaign or ad group budget** (set in 2.5) caps what one campaign or ad group spends. An **ad account spending cap** (Budget Manager, below) caps everything the whole ad account spends. The **ad group quota** (below) caps how many ad groups can be active at once. [I]

#### Ad account limits (active ad group quota)
The base quota depends on the account's monthly spend tier: [M]

| Tier | Monthly spend | Base quota of active ad groups |
|---|---|---|
| Tier 1 | under $1,500 | 50 |
| Tier 2 | $1,500 to under $150,000 | 200 |
| Tier 3 | $150,000 or more | 1,000 |

To create more ad groups, raise your monthly spend. The tier is set by the account's highest monthly spend in the past 12 months. [M] The base quota must be reviewed according to the tier level. [M] Worked example: an account spending $2,000 a month is Tier 2 and can have up to 200 active ad groups. [I] Separately, when delivery is limited the platform lists raising the CPA bid or lowering the Minimum ROAS bid as ways to win more auctions. [M]

Sources: F928, F990, F1010, F1011, F1012, F1013, F309

#### Budget Manager
**Budget Manager** is a Business Center tool that caps how much an ad account may spend; once spend reaches the preset monthly, daily or one-time budget it pauses all ads on that ad account. [M] Caps are set under Finance, then Payment management, and only Admin members and Finance Managers (with or without the admin role) can set them. [M]

| Option | What it does |
|---|---|
| Unlimited | No account spending cap; accounts use the credit line and cash balance freely. |
| Customized | You set a cap by month, by day or as a custom amount. |
| Monthly/Daily | Caps recurring spend without manual budget refreshes. |
| One-time | You can adjust or reset the budget at any period. |

[M] Other controls: change rules for several ad accounts at once by ticking their checkboxes on the Payment management page and clicking Confirm; use "Edit limit only" to add to or deduct from an existing Budget Manager balance; download the change history with Export in Business Center. [M]

Ad credits and the cap. The platform says a Budget Manager budget does not include ad credits in its amount, and recommends a $300 USD budget if you want to use a $100 balance plus $200 in ad credits. [M] Our reading: spend paid from credits still counts toward the cap, so the cap must be set to cash plus credits (here $100 + $200 = $300); with a $100 cap the account would pause after $100 of spend whichever funds paid for it. [I] No page found states this explicitly.

Worked example: with a monthly cap of $3,000, if spend reaches $3,000 on the 20th, every ad on that account is paused even if individual campaign budgets still have room. [I]

Common mistakes: setting the cap below the sum of your campaign budgets (the account pauses before campaigns finish); leaving Unlimited on when you want protection. [I]

Sources: F1027, F1028, F1029, F1030, F1031, F1032, F1033, F1034, F1035, F1036, F1037, F1038, F1039, F1040

#### Credit line funds and Payment Portfolios (outline; billing is covered in full in module 25)
A **credit line** is money TikTok lets you spend now and pay later. [I] The platform's outline: [M]
- The payments section for it is in Business Center, under Finance on the left. Only Business Center admins and ad account admins can view and operate credit line functions.
- Without a Payment Portfolio (a grouping of ad accounts that share payment funds), credit line funds must be allocated to a Business Center or to ad accounts before spending; allocating lets you set a spending budget for each. Once the credit line is established under a Payment Portfolio, ad accounts can incur pending charges directly, and you can set a Budget Manager amount for each ad account.
- Multiple Payment Portfolios are not available to every advertiser at this time. You can add up to 20; a higher limit requires your sales representative. Only users with the Finance Manager role can have access to a Payment Portfolio, shown on its User tab. Only ad accounts from other advanced Payment Portfolios can be linked to a new one.
- Credit line allocation across Payment Portfolios must not exceed 100% of the total available credit line. Example: with a $50,000 credit line, allocations of 60% and 40% are allowed; 70% and 40% (110%) are not. [I]
- Ad credits can be allocated manually: click Allocate next to the relevant ad credit.
- The available balance is shown at the top of the Payment Management page.

Verification: the spend level at which business verification is requested varies by country or region and is stated in the notification. [M]

Sources: F756, F1003, F1019, F1020, F1021, F1022, F1023, F1024, F1045, F1046, F1047, F1048, F1049, F1050

### 2.10 Bulk tools, rules and change history

Once an account holds dozens of campaigns, changing them one at a time is slow and error-prone. TikTok Ads Manager offers four families of tools for working at volume: **bulk** tools (act on many ads or ad groups at once), [**automated rules**](#automated-rules) (conditions the platform checks for you), **change logs** (a record of who changed what), and the discipline of how much to change at once. This section covers each, with the limits as published by the platform's help pages as of December 2026.

#### Bulk import: creating many ads from one file
A **bulk import** is a way to create many ads by filling in a spreadsheet and uploading it, instead of building each ad in the creation screens. The spreadsheet is a template that the platform generates for your account.

How the file is built:
- Each cell in the template is one of three kinds: a drop-down choice, typed free text, or a specific numerical ID. [M]
- Not every field is mandatory, so some can stay blank. [M]
- The row means different things depending on the creative type. For ads with non-ACO creatives (creatives you supply yourself, one per ad), each row is one ad. For ACO creatives (the platform combines your assets automatically), each row is one ad group. [M]
- Reference IDs (for example the ID of an existing campaign or creative that a row points to) are obtained by exporting an existing ad. [M]
- The file may be at most 2 MB and is listed with a 500-row limit. [M]
- CSV (a plain comma-separated text file) is the recommended file type for Chinese and Japanese content. [M]

Steps for one bulk import:
1. Download a blank template. By default it is named BulkImportTemplate, followed by the account name and the download time. [M]
2. Fill in the rows. Do not delete or edit the header row: if the headers change, the file fails to import. [M]
3. Check every cell against its required format. If even one field does not match, the whole file fails to upload, not just that row. [M]
4. Click Import Ads, choose your CSV or Excel file, and click Upload. [M]

Common mistakes: renaming a header column, typing text where a numerical ID is required, and counting rows wrongly because ACO files use one row per ad group while non-ACO files use one row per ad. [I]

Sources: F1071–F1075, F1092–F1096

#### Bulk edit, duplicate, delete and share
Bulk actions work on rows you tick in the Ads Manager table.

| Action | What it can and cannot do | Limits |
|---|---|---|
| Bulk Edit bids | Changes bids only for ad groups that support ROAS bid or cost bid. You pick the bid type (ROAS or cost) when relevant. Adjustment types are Change bid to, Increase bid by and Decrease bid by, each entered as an amount or as a percentage. You review with Submit and send with Confirm. [M] | Only ad groups with a ROAS or cost bid [M] |
| Bulk Edit text, destination links, creatives | The X icon removes one ad from the selection before you apply. To put one creative on many ads, select an ad as the base ad; Apply to all videos then copies the base ad's creative to all eligible ads. [M] | Eligible ads only [M] |
| Bulk duplicate | Works only on ad groups and ads. It does not duplicate campaigns, does not support reservation campaigns, and cannot copy ad groups and ads in the same operation. [M] | From the Campaign list: up to 20 ad groups or 50 ads at once [M] |
| Bulk delete | Items deleted this way cannot be restored once you confirm; the pop-up button Delete & Exit removes them permanently. [M] Deleting an ad does not remove its data history. [M] | None stated |
| Bulk delete in Creative Library | Tick the creatives, click Delete, then Confirm. To delete one creative, hover over it to see the deletion option. [M] | None stated |
| Bulk share of preview links and QR codes | Preview method, placement and feed type chosen for a single ad do not carry over to bulk sharing. [M] | None stated |

Two related upload rules: a bulk-uploaded zip code (postal code) list should be a single column with one code per row, and codes should be 5 digits; if you upload zip+4 codes, only the first 5 digits are used. [M] Custom column views in the table can be saved and their column order changed; you can add campaign, ad group and ad IDs as columns, which helps when you need IDs for a bulk import. [M][I]

Worked example of a bulk bid change: ten ad groups use a cost bid of $8.00. Choose bid type cost, adjustment type Decrease bid by, enter 10%, review with Submit and apply with Confirm. Each bid becomes $8.00 − $0.80 = $7.20. [I]

Common mistakes: expecting bulk duplicate to copy a whole campaign (it does not), and bulk deleting an ad to "tidy up" before checking whether anyone still needs the report, since the deletion is permanent even though its past data history is kept. [M][I]

Sources: F1065, F1085–F1091, F1097, F1102–F1108, F1109, F1110, F1270, F1271, F1272, F1295, F1296

#### Automated rules
An **automated rule** is a saved instruction of the form "if these conditions are true, do this action", which Ads Manager checks for you so you need not watch the table all day.

Structure and limits:
- Each rule supports up to five conditions. [M]
- Phrases (conditions) set inside one rule share one rule ID and combine with AND, meaning all must be true. Phrases set in two separate rules have different rule IDs and combine with OR, meaning either can trigger. [M] Rules can combine phrases with AND or OR in this way. [M]
- If an account has more than 500 items in a category, a rule covers only the 500 most recently created items. [M]
- Rules do not work on reservation ads, Promote ads, or campaigns created in TikTok Shop Seller Center. [M]

Schedule:
- Continuously: conditions are checked every 30 minutes. [M]
- Once: runs at one set date and time, then turns off automatically. [M]
- The timezone converter defaults to the account's timezone. When a scheduled time overlaps a daylight saving change, the rule stays aligned to the selected UTC time (so the local clock time shifts by an hour). [M][I]

Notifications: a rule can email you. Notifications can be set for up to three specific times a day. The Also notify me setting sends an email every time the rule runs, even when conditions are not met. A rule can also email when campaigns have spent 80% of their lifetime budget. [M]

Guidance from the platform on useful rules:
- Turn off an ad when lifetime cost is above X and lifetime conversions are below 1. [M]
- Turn off an ad when it is older than X days and its cost over the last X days is below Y. [M]
- Do not use Today as the time range; Lifetime or Last X days is more common. [M]
- Rules can pause underperforming ad groups to stay within quota limits (see 2.9). [M]

Worked example: lifetime budget $1,000. The 80% budget alert fires when spend reaches $800. [I] A "stop-loss" rule: one rule with two phrases (lifetime cost above $30 AND lifetime conversions below 1) turns off an ad that has spent $30 with no conversion. If you instead put the two phrases in two separate rules, either one alone would switch the ad off, so an ad with 5 conversions but $31 lifetime cost would also be switched off. [M][I]

Why Today is a poor range: it starts from zero each morning, so early in the day almost any ad has low spend and few conversions and the rule would judge it on a tiny sample. [I]

Common mistakes: placing AND conditions in separate rules (they then combine with OR), forgetting the 500-item cap in large accounts, and using a rule on a campaign type that rules do not support.

Sources: F1060–F1062, F1066–F1069, F1076–F1084, F1114

#### Change logs and activity logs
A **change log** records changes made in the account. You can export change logs by selecting a category and a time range. [M] For activity across Business Centers (members, partners and what they did), click Export in the top right corner to download the activity log as an Excel file. [M] Use them to answer "who changed the budget and when" when performance shifts.

Sources: F1070, F1297

#### How much to change at once
After three days of delivery, change one thing at a time. A TikTok blog page (published 26 June 2022, no later update date) says to adjust budget or bid by no more than 20% per change [M]; the Gross Revenue best practices page for TikTok Shop ads (February 2025) gives the same 20% for that bid type, with one change every 2 days [M]. The 2026 About Budget page (July 2026) allows up to 40% per adjustment during learning and 30% after, and the Budget best practices page (August 2026) says within 50% after learning [M]; these differ, and the one statement of the budget step sizes above says which figure to use when unsure (the smaller). [I] Worked example under the 20% figure: a $50 daily budget can move to at most $60 (or down to $40) in one step. [I] You can change the bid strategy at any time. [M] When you raise the budget of Maximum Delivery or Highest Value ad groups, follow the platform's Auction Ads best practices. [M] For Smart+ Web campaigns, the platform advises letting them run 7 days without significant edits to bid, audience or creative, and using split testing to check the lift. [M] The platform typically advises against manual split tests, because competing campaigns can make the results less accurate. [M] See also the practitioner note below on why frequent edits are risky.

Unlinking a TikTok account from an ad account may affect existing ads that use that identity, so the platform recommends pausing the relevant campaigns first. [M]

Sources: F1058, F1101, F1112, F1113, F1262–F1264, F1336, F1337, F865, F1339, F1354

#### Verification and account details
Only an account admin or owner can edit verification information. [M] To request an account review, go to Tools in the top header bar and click Account setup. [M] Verification documents must show all four corners, and the ID number you type must match the government-issued document. [M] Trying to get around the review system with false or misleading information is prohibited and can lead to enforcement on the account. [M] Changing the client company name later triggers an ad review. [M] In the EU, EEA and Switzerland, TikTok cannot publish an ad without payer information: it must name the person or entity on whose behalf the ad is shown and the person who paid, who can be a different person. [M]

Sources: F1063, F1064, F1118, F1171, F1245, F1265, F1267–F1269

### 2.11 Store, shop-platform and partner connections

This section is an overview; module 07 gives the detail. The aim is to know what must exist before a store can feed products and conversions to TikTok, and who can do what.

#### Common setup pattern for storefront platforms
Storefront (e-commerce) platforms such as Shopify connect through an app or channel inside the platform's own admin. Across the setup guides the same parts recur:
1. Install or open the TikTok app or channel in the storefront's admin. [M]
2. Log in to an existing TikTok For Business account or create one. An existing one linked to your TikTok account connects automatically. [M]
3. Choose the Pixel. You can create and install a new TikTok Pixel or connect an existing one, and TikTok recommends a new one. If a pixel code already sits on the website, remove it before installing the new one. [M]
4. Optionally turn on [**Advanced Matching**](14-glossary.md#advanced-matching), a setting that shares customer details (which may include email, phone number, name and location) so TikTok can target people likely to convert. Turning it on means agreeing to share that data, and advertisers should make sure their privacy policy reflects it. [M] It must be enabled to use TikTok retargeting products. [M]
5. Sync the product catalog (the list of products used for catalog ads). Open each section to confirm, then click Finish. [M]

#### Platform-by-platform notes
| Platform | Where to start and what is required |
|---|---|
| Shopify | Requires administrator access to the Shopify store. Confirm market, language and currency settings before syncing products. From Shopify: install the TikTok app, connect accounts and assets, sync products, create the campaign. From Ads Manager: create a website conversion campaign, complete the Shopify data connection when prompted, then return to Ads Manager. In Shopify, Advanced Matching is switched in pixel settings of the TikTok channel app. [M] |
| Wix | Apps, select TikTok, click Connect, then connect your TikTok assets. [M] |
| Adobe Commerce | Download the TikTok app from the Adobe Commerce Marketplace, then open the TikTok Ads Platform from the left-hand menu. [M] |
| Ecwid | Sales Channels, or search the App Marketplace. Storefront is only for merchants already onboarded. Shopping, Product Links and boosting posts through Promote require an account with organic presence. [M] |
| SHOPLINE | Needs Admin and Ad Account access to the Business Center and access to the Channel Integration page. The Catalog step creates a catalog sync with the Business Center. [M] |
| Cafe24 | Under Sales Channel. [M] |
| Base | Channels, or search the App Marketplace. [M] |
| FutureShop | Promotion Management, find TikTok, click Get Certified. Product sync needs the title, description and category, all filled in correctly. [M] |
| Mercado Shops | TikTok is in the left column of the dashboard. [M] |
| Tray | Marketing in the left-hand menu. [M] |
| Haravan | Remove existing pixel code before installing the new pixel. [M] |

Automatic catalog sync in the TikTok channel setup gives access to Collection Ads and Dynamic Showcase Ads, which may take up to 48 to 72 hours from setup. [M] A store can launch Shopping with 1 product; the recommended range is 5 to 2,000. Products with variants such as sizes or colors can be synced. [M] On Ecwid, organic purchases can be tracked with the Pixel and Store Manager at aggregate and product level; people view product details in the TikTok app but buy on the merchant's website. [M]

Amazon integrations (Buy with Prime and Multi-Channel Fulfillment) need a Shopify or WooCommerce store already connected to TikTok. Add the TikTok Ads for Buy with Prime app from the Buy with Prime Marketing console. Use the same account or pixel already connected to the store, and existing catalogs can be reused. Product sync takes about 24 to 48 hours. [M]

Pixel history, dated: three new e-commerce events were added to the Pixel event set and the Shopify TikTok app from December 9, 2020, and Ads Manager reporting for them was not available until December 29. [M] Pixel partnerships with BigCommerce, Ecwid, PrestaShop and Square were announced on September 23, 2021. [M] Developer Mode was required for web Advanced Matching and Dynamic Product Ads retargeting (January 2021 note). [M]

#### Store Manager and Shop Ads
**Store Manager** is the tool for managing a TikTok Shop's products. It opens from TikTok For Business or Business Center, or by a deep link from the commerce platform. It does not need an ads account. Ads accounts show on its Ads tab only with the right Business Center and user authorization. [M]
- Every SKU under an SPU must be approved before it appears in the storefront. [M] (A SPU is a product entry and SKUs are its individual variants. [I])
- Storefront Status on adds the product to the top of the store; off removes it. Items cannot be re-ordered; the most recent is on top. There is no preview; check changes in the TikTok app. [M]
- Summary metrics combine paid and organic traffic. [M]

Shop Ads campaigns can be activated, paused or modified in the Seller Center app. US sellers click Marketing in the Seller Center left-hand menu before Shop Ads. [M] Seller Center and Ads Manager numbers can differ: Seller Center video reports exclude TikTok accounts that are not the shop's Official or Marketing Accounts, and Shop Ads credit an order to the day of the ad click even if the order comes 7 days later. [M] Example: click on March 1, order on March 8, the order is counted on March 1. [I] Keyword expansion for Shop Ads is available in the US and Southeast Asia and is rolling out elsewhere. Keywords show in the keyword report about 11 hours after delivery starts, and those with no impressions do not appear. [M] The platform recommends waiting a couple of days before judging keyword performance. [M]

#### Partners and payment
In bulk partner setup you select the ad accounts to share and assign the partner a role. To request a partner's advertiser account, enter its Account ID and choose Analyst, Operator or Admin. [M] Removing a Company from the Partner page is permanent. When both Companies and Other accounts tabs appear, use the Companies tab first. [M] TikTok reviews a request to edit a media agency partnership start date within 7 business days. [M] A **Payment Portfolio** is a single workspace to view and manage payment options across TikTok for Business platforms. [M]

Sources: F1098, F1117, F1120–F1131, F1132–F1164, F1213, F1226–F1228, F1237–F1241, F1281–F1288, F1303–F1311

### 2.12 Optimization scores, recommendations and new products

#### Account Optimization Score
The **Account Optimization Score** runs from 0% to 100% and shows how closely an ad account follows TikTok's optimization best practices. It refreshes daily and appears on the Ads Manager dashboard or in the Recommendation center (hover over Tools at the top of the dashboard, then click Recommendation center). Enrolled users receive score emails by default at their registered Ads Manager address. [M]

What it is worth: TikTok client testing (Q2 to Q3 2024) reported that a 10% score improvement was linked to a 10% ROAS increase. The platform states the test results are for information only and may not match your results. [M] A link in a test is not a promise; do not treat raising the score as an end in itself. [I]

Account Optimization recommendations are not available to every account and depend on campaign type and objective, so some may not appear. One example: use at least 12 videos each month in Smart+ or GMV MAX campaigns to avoid ad fatigue. [M]

Sources: F1059, F1165–F1170, F1193–F1195

#### Practical rules from best-practice pages
- Broad targeting: set only essential constraints. [M] For Shop product ads, run as many products as possible, keep the schedule as long as possible, and avoid audiences that are too broad or too narrow. [M]
- With several Smart+ app campaigns, give each different targeting or creative. [M]
- Advertisers turn off Search placement when it is not intended. [M]
- Catalog roles: Catalog Management can upload or update products and create product sets; Ad Promotion cannot upload but can create product sets. [M]
- Preloading: sites should be mobile-optimized and compressed; inactive campaigns, ad groups and ads are not preloaded; to opt out, contact a TikTok sales representative or support. [M]

Sources: F1172, F1173, F1197–F1199, F1260, F1261, F1275–F1278

#### iOS real-time reporting
Real-time conversion reporting for iOS is generally available through the TikTok App Events SDK version 1.5.0 or above and not yet through the App Events API. Eligibility is shown when creating an iOS 14 dedicated campaign. Your mobile measurement partner (MMP) must be configured: AppsFlyer, enable Advanced Data Sharing; Adjust, configure the probabilistic modelling attribution window; Airbridge, Extended Privacy Control; Branch, Predictive Aggregate Measurement; Kochava, the modeled lookback window; Singular, the Advanced SAN toggle; Tenjin, the probabilistic modelling window. Once an app qualifies and hits the SKAN campaign limit, turning off SKAN reporting and attribution allows more campaigns. [M]

Sources: F1174–F1178, F1246–F1252

#### Smart Bid Protection and Smart+ Bid Protection
These are incentives for app campaigns. TikTok decides eligibility, may issue ad credits at its discretion and may withdraw the incentive at any time. [M]
- IAA tROAS (in-app ad revenue, target return on ad spend) Smart Bid Protection: objective must be App Installs, on Android or on iOS 14 dedicated-campaign-eligible apps; the SDK must be above 1.5.0. Compensation is calculated for each calendar day in the advertiser's time zone. Any negative operation (a harmful edit) in the cold-start period T to T+3 cancels compensation for the whole lifecycle; from T+4 a negative operation forfeits only that day. [M]
- Minis: eligible strategies are D0 IAA or IAP tROAS for Mini Dramas, Day0 IAA tROAS for Drama Series, D0 IAA tROAS for Mini Games. Daily minimums: Mini Dramas 1 purchase (IAP) or 300 ad impressions (IAA); Mini Games 300 impressions; Drama Series 500 impressions. [M]
- Value-based optimization for apps: allow at least 7 days of learning; IAA Day 7 requires the latest SDK; IAP D7 Highest Value is Android only. [M]
- Beta features: TikTok cannot guarantee outcomes, and testers may receive credits depending on features tested. [M]

Sources: F1182–F1189, F1192, F1196, F1254–F1258, F1312, F1313

#### Growth Max for Mini Games and Mini Dramas
Mini Games and Mini Dramas are short games and series inside TikTok. Register them as Mini assets in Business Center before launching a Growth Max campaign. [M]
- Mini Games: Cocos, Laya or Unity engine with Native Runtime; verify organization as a registered business and legitimate publisher; basic information set on the Developer Portal and submitted for approval; protected-data access for the U.S. launch only. [M] Campaigns: choose TikTok Mini Games as optimization location; only in-app advertising Day 0 value-based optimization toward ad revenue ROAS; Highest Value and Target ROAS; TikTok placement only; location targeting only where registered. Set reporting via Campaigns tab, Custom table. Check the game opens at the destination URL. [M]
- Mini Dramas: publish content and set up content monetization first. Choose Mini Dramas as optimization location; for IAA enter Ad revenue in Select value; add the URL and check it opens; target only registered locations. [M]

Sources: F1186, F1190, F1191, F1205–F1208, F1212, F1215–F1225

#### Other product lines
- Showtimes: for movie ads; you must be on the allowlist. Needs a trailer MOV or MP4 up to 100 MB (under 2 minutes recommended) and the IMDb ID (7 or 8 characters after "tt"). Header logo under 5 MB, horizontal; text header the movie title or studio name. Ticketing: All ticketing partners or Fandango only; with Fandango only enter only its UTM parameter, and users go directly to Fandango; Fandango may not support special characters in UTM. Create a Showtimes Page in Assets and attach at ad level. [M]
- CPAS (collaborative ads): currently only for Tokopedia products; submitting the registration in Seller Center generates the catalog; no catalog for TikTok Shop products. Product Shopping Ads in Seller Center app: invited sellers in Indonesia only. [M]
- Other: TopSearch automated keywords where available; Search ads have no ad format controls; Edit Match Type picks broad, phrase or exact per keyword. [M] Organization Accounts accept only a one-time password. Show through ads only means paid traffic only, hidden from organic, and stops members publishing posts on the profile. [M] A shared custom conversion works only in Smart+ campaigns. [M] Other items: ad group comments need Turn off confirmation; Download Leads troubleshooting (disable blockers, Incognito, other browser); non-Chrome browsers allowed. [M]

Sources: F1100, F1181, F1201–F1203, F1209–F1211, F1229–F1236, F1289, F1291–F1293, F1298–F1302

## 3. Practitioner evidence

#### Pixel measurement
One practitioner opinion bears on what the Pixel can be expected to count. It is an opinion with no test shown.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Practitioner author, July 2026 | Says the TikTok pixel undercounts conversions where purchase paths are long, behaviour happens offline, or the product is a subscription | Categories named by the author; region not stated; no test shown | No official page found says this; the official pages only describe how the Pixel is installed and shared |

Sources: F287

#### The learning phase threshold
Only one trade-press source (vendor-neutral news site PPC Land) speaks to this, and it reports that TikTok's own pages disagree.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, September 2026 | Says TikTok's "About Learning Phase" page puts the drop in volatility at about 25 campaign results or seven days, while TikTok's FAQ still uses 50 conversions [P] | Summary of two TikTok pages | Read 2026-12-18: the Learning Phase page does say about 25 results or 7 days, and its FAQ address (ads.tiktok.com/resources/help/article/learning-phase-faq) returned the same page with no 50; the 50 is on other pages (troubleshooting, Smart Performance, CBO). The two are different things: volatility declining and the count for passing [M] |
| PPC Land, September 2026 | In complex sales with a 7 to 21 day conversion lag the learning status can clear before the data it depends on is reported [P] | Opinion by the author; complex sales | No official page found addresses conversion lag and learning status |

Sources: F687, F688

#### Benchmarks: cost and click metrics (CPM, CPC, CTR)
Vendors publish medians from their customers' accounts. The numbers differ between vendors because samples, periods and industries differ, so use one source consistently and read it as a rough range.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor Triple Whale, via a third-party article, 2026-07-22 | 2025 median TikTok CPM $13.26, up 16% on 2024, versus $14.19 for Meta; CTR up 13.74%; across ten DTC (direct-to-consumer) industries median CPM ranged $3.79 to $6.33 | Triple Whale platform data, Jan-Dec 2025; paid TikTok ads; region not stated | Not covered by any platform page found |
| Vendor Triple Whale, own blog, 2026-03-24 | Overall median TikTok CPM $4.08 versus Meta $15.72 | Over 6,000 ecommerce brands; overall medians | Not covered by any platform page found |
| Vendor twominutereports, 2026-10-28 | Median CPC lowest in Internet Finance ($0.08), highest in Utility Software ($1.22), Travel $0.98; median CTR highest in Consumer Electronics (2.59%), then Transport (1.62%), lowest Travel (0.22%) | 2025, global, median per industry, more than 2,500 advertisers on the vendor's reporting platform | Not covered by any platform page found |
| Author of the first article | Reads TikTok's 1.77% CTR as counting all click types including profile visits, not only destination clicks; says a 0.6% link CTR is strong on TikTok but a warning on Meta | Author's reading, not a label from Triple Whale | Compatible with the platform's statement that click handling depends on ad format (see 2.7) |
| Author of the twominutereports article | A CPC below $0.25 is good for efficient industries; if CPC is more than 20% above your industry median over the last 30 days, do not scale yet | Opinion, no test shown | Not covered by any platform page found |

Sources: F939, F944, F945, F946, F947, F953, F954, F955, F956, F957, F958, F962, F964, F991, F992, F993

#### Benchmarks: CPA, CVR and ROAS
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor Triple Whale via third-party article, 2026-07-22 | Platform median CPA $32.74 and ROAS 2.21 versus Meta $38.19 and 1.86; most DTC industries under $22 median CPA; lowest Pets & Animals $13.46 and Health & Wellness $16.87; highest Electronics $31.25 (author attributes this to research-heavy purchases); 2025 vs 2024: conversion rate down 6.2%, ROAS down 5.7%, clicks up | Jan-Dec 2025; region not stated | No platform page gives comparable figures |
| Vendor Triple Whale, own blog, 2026-03-24 | Overall median CPA $15.78 versus Meta $39.73; by industry Pets and Animals $1.36, Beauty $7.70, Food and Beverage $7.98, Electronics $28.28 (nearly $8 above the next) | Over 6,000 ecommerce brands; the page states a period of Nov 2025 to Oct 2026, which is later than the page date | No platform page gives comparable figures |
| Vendor Triple Whale report | CPAs dropped 13.6% and ROAS improved while CTR and CVR declined | TikTok ads, 2025 year over year, Q4 2025 framing, five industries | Disagrees with the first row on ROAS direction; conditions differ |
| Vendor twominutereports, 2026-10-28 | Travel highest median CPA ($66.54) with CVR 1.04%; Convenience Services CPA $0.14 (the same article gives $0.13 elsewhere) and CVR 10.53%; Primary Sector highest CVR 18.95%, then Games 14.91% and Franchising 14.64%; Machinery Equipment, Travel and Chemicals & Energy lowest CVR; most industries' median CPA between $3.75 and $10.10 (author's reading); Transport median spend $9,321.91; Games about 7.1 times the median conversions of the next industry (app installs and signups) | 2025, global, medians, over 2,500 advertisers; medians show the typical advertiser rather than being pulled up by big spenders | No platform page gives comparable figures |
| Author of twominutereports | CVR above 6% is strong and above 8% exceptional; if CVR is below your industry median audit load speed, offer clarity and one visible CTA; if CPA is more than 30% above the median check CTR and CVR before cutting budget; CPA is unreliable during learning, so wait | Opinions, no test shown | The learning-phase point agrees with the platform's note that CPA fluctuates until about 50 conversions |
| Author of the first article | If CVR is at or above benchmark but CPA is high, the problem is CPM or audience, not the post-click experience; for low-ROAS categories with long purchase paths or offline sales, compare blended ROAS (total revenue / total TikTok spend) with platform ROAS before cutting budget | Opinion | Consistent with CPA = CPC / CVR in 2.7 |

Sources: F940, F941, F942, F943, F950, F951, F952, F959, F960, F961, F963, F965, F966, F968, F994, F995, F996, F997, F998, F999

#### Break-even ROAS
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Author of the first article, 2026-07-22 | Break-even ROAS = 1 / gross margin; a 1.5 ROAS is profitable at 70% margin but not at 60% | Author's formula and example; any advertiser | Matches our arithmetic in 2.8 (1 / 0.70 = 1.43; 1 / 0.60 = 1.67) [I] |
| Triple Whale article, 2026-03-24 | Divide 1 by the share of each sale kept after product and shipping costs | Method recommended for ecommerce brands, any platform | Same formula |

Sources: F948, F949, F967

#### Optimization, testing and edit discipline
One author recommends testing; account data on conversion lag; plus benchmarks and a warning on frequent edits.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| twominutereports.com (blog), October 2026 [P] | Test a new creative opening against your best for 7 days before judging | Opinion; no test shown | Consistent with the platform's 7-day no-edit advice for Smart+ Web |
| Same source, 2026 [P] | Fewer than 1.1% of clicks converted immediately in Travel, Real Estate, Franchising | Account data, 2025, global | No platform page found gives this |
| Same source [P] | For Travel and Real Estate, reach or lead-generation first, then retargeting | Opinion; high-consideration verticals | No platform page found says this |
| Triple Whale (vendor) via influee.co, July 2026 [P] | Lowest median CVR 2025: Sports and Outdoors 1.49%, Health and Wellness 1.68%; highest: Home and Garden 2.42%, Toys, Art and Collectibles 2.38%, Apparel and Accessories 2.37% | Ten DTC industries; region not stated | No official benchmarks found |
| Same source [P] | Highest median CTR: Electronics 0.73%, Apparel and Accessories 0.69% | Same | No official benchmarks found |
| PPC Land, September 2026 [P] | Software with write access such as AI agents can trigger repeated learning resets through frequent edits | Opinion; written about Meta AI Connectors from April 2026, not TikTok | Partly in line with the advice to change one thing at a time |

Sources: F1115, F1242, F1243, F1315–F1318

## 4. Field hypotheses (untested)

#### Setup requirements and structure (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, 2026 (Bangladesh setup tutorial) | TikTok ad setup needs three parts: a TikTok user account, a Business Center account and an Ads Manager account | Create an ad account without a center and check it can run ads | Contradicted: official pages say a Business Center is optional |
| Same video | A Business Center can be created without a TikTok user profile, which can be linked later | Create a center with only an email and check that no profile is demanded | Partly supported: official pages say a TikTok for Business account is required first, and do not mention a personal profile |
| Same video | Ad setup works from Bangladesh without a VPN or suspensions | Try setup from that country and note any block | No platform page found says this; availability by country is a platform list |
| Creator video, 2026 (Ads Manager and Business Center setup) | Ads Manager account setup asks for email, password, business name, website URL, industry, phone, country, currency and time zone | Walk through sign-up and compare fields | Partly supported by official pages; no official list of the fields found |
| Same video | The Tools tab holds Audiences, Comments, Creative Library, Video Editor, Ad Preview and Events manager | Open the Tools menu | Partly supported: the official pages confirm the Creative library, video editor and Comments Manager |
| Same video | Account Setup holds billing details, VAT, primary contact, Account Health and the Brand Safety Hub standard inventory filter | Open Tools, then Account setup | Partly confirmed: a platform page states primary contact and billing info are updated in TikTok Ads Manager under Tools, Settings, Account setup [M] ([source](https://ads.tiktok.com/resources/help/article/receipt-and-invoice?lang=en)); VAT, Account Health and the Brand Safety Hub filter are not confirmed on any page found |
| Same video | A Business Center shares pixels, catalogs, custom audiences, leads, TikTok profile access and TikTok Shops across connected ad accounts | Check the Assets area | Partly supported by official asset rules |
| Same video | The Business Center Activity Log records who acted, the activity type, the target account and the time | Open the log and inspect the columns | No official page found confirms this |
| Creator video, 2026 (Bangladesh tutorial) | Business Center setup needs email, password, advertiser type, website, country, business name, industry, phone, center name and time zone | Walk through setup | Partly supported; official pages say information entered may not be changeable later |
| Creator video, 2026 (user tutorial) | The dashboard opens at ads.tiktok.com while logged into a TikTok account | Try it | No official page found says this exact route |
| Same video | Add a user under Users, then Add Member, by entering their email | Try it | Partly supported by official member rules |
| Creator video, 2026 (user tutorial) | Invited users get an email that must be accepted, and identity is checked with a one-time code | Invite a test address | Partly supported: official pages require a code when removing members and when changing contact details |
| Same video | Roles are Admin (full control), Standard (runs campaigns), Finance Manager (payments) and Finance Analyst (financial data only) | Compare the role list in the member form | Partly supported: official pages confirm Admin, Standard and finance roles but the pages do not name these two |
| Creator video, 2026 (Bangladesh tutorial) | Business Center verification needs a government ID card and business details, and takes about 72 hours when seeking an unlimited spend limit | Time a real submission | Partly supported: official pages say review may take up to two business days; no official page found mentions a spend limit tied to it |
| Creator video, 2026 (Smart Performance Campaign test, creator-reported account data) | A Smart Performance Campaign needs a 3-day learning period: day 1 poor, day 2 variable, judge on day 3 | Run one and log daily results | No official page in this section covers it; see the Smart+ module |
| Creator video, 2026 (Smart+ comparison) | Smart+ campaigns accept up to 30 creative assets and 5 text options | Open a Smart+ ad group and count the slots | Partly supported; check the Smart+ module |
| Same video | Smart+ campaigns have a logo icon that sets them apart in Ads Manager | Look at the campaign list | No official page found says this |
| Creator video, 2026 (campaign objectives) | Objectives are Reach, Traffic, Video Views, Community Interaction, App Promotion, Lead and Sales | Open the objective picker | Consistent with the official pages |
| Creator video, 2026 (Events API) | The Events API token is generated at Business Center, Assets, Events, Web Events, Pixel Settings, Generate Token | Follow the path | Partly supported by official pixel pages |
| Creator video, 2026 (Pixel and GTM) | Pixel and Conversion API tracking is set up under Tools, then Events | Follow the path | Consistent with the official pages |
| Same video | Use TikTok Pixel Helper and the Test Events tool to check live tracking | Install the extension | Partly supported: official pages recommend the Pixel Helper |

Sources: F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F244, F243, F245, F246, F247, F248, F249, F284, F288, F289

#### Claims from creator videos [S] (2.3 and 2.4)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: How To Set Up A TikTok Ads Manager & Business Center (in 2026) | Ad accounts join a Business Center by creating new ones or requesting access by ad account ID, with Admin, Operator or Analyst roles [S] | Follow the steps in a test Business Center | Matches the help pages above |
| Same video | Linking a TikTok business account in User Settings lets you run Spark Ads using organic profile videos [S] | Check the Spark Ads option after linking | Partly supported: the help pages require the Existing posts permission |
| Video: TikTok Business Center & Ads Manager Setup Tutorial, Complete A to Z Guide | Creating a Business Center asks for the primary ad account name, USD currency and an estimated spend tier of $200 to $1,000 [S] | Walk through setup | No official page found lists these options |
| Video: TikTok Business Center Tutorial: How to Add Users & Assign Access (2026) | Invited users can get permissions for Advertiser Accounts, connected TikTok Accounts and Pixels; Pixel permissions include toggles for Edit Pixel and Pixel Ad Delivery [S] | Open the permission screen for a Pixel | Partly supported: official pages name asset types but not these toggles |
| Same video | Admin Permission is full control and Operator Permission is restricted campaign execution [S] | Compare with the capability table | Matches the official table |
| Video: The NEW Way To Run TikTok LEAD Ads | Ad level identity can use an authorized Business TikTok Account for Spark Ads, or a custom identity with logo and name [S] | Check identity options in ad creation | Partly supported |
| Video: How to Set Up TikTok Events API | Advanced matching accepts plain-text email and phone [S] | Not worth testing | Contradicted: official pages say email and phone reach TikTok only as SHA-256 hashes, so always hash them |
| Video: TikTok Events API Setup On Kajabi 2026 | Events API setup needs a browser GTM with a GA4 tag, a Server GTM container, a Pixel ID and an Access Token from Pixel Settings [S] | Follow in a test container | Partly confirmed: a platform page states the Events API access token is in the Pixel's Settings tab, at the bottom under Events API [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-givy-eapi-implementation-guide?lang=en)); no page found in this set confirms the GTM, GA4 and Server GTM parts |

Sources: F422, F502, F424, F506, F507, F703, F505, F503, F508

#### Claims from creator videos [S] (2.5)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: Campañas Smart+ de TikTok Ads | Smart+ ad level allows up to 10 call-to-action options; the Sales objective lets you choose a manual campaign, Smart+ or a search ad plan [S] | Open the ad step of a Smart+ campaign | No official page found confirms the 10; the objective choices are partly supported |
| Video: How To Create A TikTok Smart Performance Campaign | A Smart+ (formerly Smart Performance Campaign, SPC) ad takes up to 30 videos and 5 ad texts; under Website Conversions it combines ad group and ad creation into one step [S] | Count the upload limits in a test ad | Both are scoped: no official page found confirms the per-ad numbers |
| Video: My $173k/m TikTok Ads Testing Strategy (Smart Performance Campaigns) | SPC testing budget is $300 to $400 per day, set as $50 or $100 per creative asset; SPC is enabled under Custom Mode, Website Conversions, Campaign Type, or by support ticket; start the schedule at midnight so the daily budget is not spent quickly before midnight [S] | Run a small test and compare cost per result | No official page found covers these |
| Video: STOP Wasting Money on TikTok Ads (2026) | Smart+ AI mode can be switched on or off while creating a campaign; CBO has a $20 minimum daily budget; ad group targeting covers country, city or state, age, gender and interest categories; an Organic Comments toggle turns public comments on or off [S] | Check the campaign creation screens | The $20 is close to the official $20 ad group minimum but the official $50 campaign minimum applies to campaigns; comments toggle matches the official User comment setting |
| Same video | The Sales objective sets the destination (Website, App or both) and has an optional Search Campaign toggle [S] | Check the objective screen | Partly supported |
| Video: The NEW Way To Run TikTok LEAD Ads | A Lead Generation ad group requires a minimum $30 daily budget with Maximum Delivery bidding; leads can go to a Website landing page or an Instant Form with CRM integration; testing starts with broad targeting [S] | Create a Lead Generation ad group and read the minimum | No official page found gives a $30 minimum; the official ad group minimum is $20 |
| Same video | Account data: an average of $1.00 per lead, with 1,600 leads at $1.00 and 300 at $0.73; a retargeting setup using Website Conversions, Complete Registration, a custom audience, TikTok placement and a $20 daily budget; retargeting audiences include 180-day website traffic and business account engagements (6-second views, profile visits, followers) [S] | Reproduce with your own offer and compare | One advertiser's results; not covered by official pages |

Sources: F500, F689, F501, F690, F504, F691, F692, F694, F695, F696, F697, F693, F698–F702, F423

#### Creator-video claims about event setup and tracking [S]
Treat these as claims to test in your own account, not as rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on Events API setup | Setup needs a Pixel ID, an access token generated under Pixel Settings, and a Test Event Code | Follow the steps on a test pixel and confirm events appear in Test Events | Related to the platform's Events API testing note (2.6) |
| Same creator | Recommended tracking sets up both the web pixel and the server-side Events API with deduplication | Compare reported purchases with deduplication on and off against your store's order count | Not stated by a platform page in these sources |
| Same creator | Deduplication needs the same unique Event ID on the browser and server events; it keeps the pixel event and discards the duplicate server event | Send one test purchase through both paths with one Event ID and check that one conversion is counted | Not stated by a platform page in these sources |
| Creator video on Kajabi setup | Server-side events are verified with a Test Event Code under the Test Events tab | Send a server test event and look for it in Test Events | Related to the platform's Diagnostics notes (2.6) |
| Same creator and a Stape template video | A server Google Tag Manager (GTM) setup using a Stape tag template sends GA4 trigger events to TikTok as server-side Lead events; the template maps event name, web data source, access token, pixel ID, test code and Event ID | Build in a test container and check Test Events | Third-party tooling; not a platform page |
| Creator video on a 2026 guide | Events API recovers 30% to 50% of conversion data lost to ad blockers and Safari restrictions | Compare conversions reported before and after for a month against your store's order count | No platform page found states this figure |
| Same creator | Dual tracking fires pixel and Events API at the same time; the payload has event name, value, currency, timestamp, content type, product ID and SHA-256 hashed user data including TT_CLID | Inspect the payload in Test Events | Not stated by a platform page in these sources |
| Same creator | TT_CLID (TikTok click ID) stored in a first-party cookie and passed to Events API gives near 100% matching confidence; aim for an Event Match Rate of 80% or higher | Track the Event Match Rate before and after storing the click ID | Partly confirmed: a platform page about catalog event match rates says to aim for a rate approaching 100% [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-increasing-catalog-event-match-rates?lang=en)); no page found states the 80% figure or the click ID claim |
| Creator video on GTM | Web GTM requires firing the TikTok base code as Custom HTML on all page views before event tags; standard events are Page View, View Content, Add to Cart, Initiate Checkout and Place Order or Purchase | Use Pixel Helper after setup | Related to the standard-event note (2.6) |

Sources: F780, F781, F782, F783, F789, F790, F791, F792, F793, F794, F795, F796, F797, F1000

#### Creator-video claims about campaign setup, testing and costs [S]
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator videos on Smart+ and Smart Performance Campaign (SPC) | A Smart+ ad group asks for destination URL, pixel, purchase event, optimization event, daily budget, language and location; an SPC ad group asks for pixel, optimization event, comment and video download toggles, location, language and an age exclusion (under 12 in one video, under 18 in another) | Open the create flow and compare | The two videos differ on the age exclusion and this is not reconciled |
| Creator video on SPC | SPC bids Lowest Cost with a Highest Value goal; goal choices are Conversions for lower CPA or Value for higher average order value | Run one campaign of each goal at equal budget | The platform describes value goals in 2.6 |
| Creator videos on testing | Bulk-upload 4 video creatives with hook variations, 2 ad texts and a landing page URL; phase one runs two identical campaigns with two creatives at a minimum of $20 per day for one week; phase two runs the winning creative against two audiences at $20 per day for one week | Replicate and compare CPA across cells | The platform advises seven days before judging value campaigns |
| Creator video on split testing | A winning test shows CPC below $1.00 and CPM below $25.00; one test produced $4.51 per lead; at $4.51 CPA, 1,000 leads cost $4,500 (our arithmetic: $4,510) and 3 products at $1,500 each are needed to cover spend [I] | Check your own CPC and CPM against these ceilings | Rule of thumb only |
| Creator videos on SPC results | One account got a CPA under $20 on a $50 per month subscription; another got a $39 CPA on a $120 payout offer at a 5.3% conversion rate | Compare to your own offer economics (2.8) | Single accounts, not general |
| Creator video on ad comments | Unmoderated negative comments raised ad spend and hurt ROAS | Compare ad groups with and without comment moderation | No platform page found says this |
| Creator videos on ad setup and lead forms | Ad setup includes landing page URL, linked profile, video asset and one Shop Now CTA; the Simple Lead Form collects name, email, phone and privacy policy, then redirects to a Book a call page; form layouts are Simple Form, Rich Content and Card Layout; ad text up to 100 characters with the hook under 30; automated review takes about 4 to 5 to 10 minutes (the stated range is unclear) | Check in the ad creation flow | Not confirmed by a platform page in these sources |
| Creator videos on billing | Up to $6,000 USD ad credits for spending $10,000 USD in the first 30 days; up to $1,500 in 1-to-1 credit matching for new accounts; payments accept Amex, Visa, Mastercard, PayPal and pre-funded cash balance; billing setup needs a dual-currency card and a $10 USD minimum deposit plus 5% VAT | Check the offer in your own account; offers vary by region and date | Not confirmed by a platform page in these sources |

Sources: F778, F779, F784, F785, F786, F787, F788, F969, F970, F971, F972, F973, F974, F975, F976, F1001, F1002, F1051, F1052, F1053, F1054, F1055, F1056, F1057

#### Video claims to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How To Run TikTok Ads That Are NOT Expensive in 2026" [S] | Third-party tool Tower Cut auto-hides negative ad comments on Facebook, Instagram and TikTok, keeps positive ones | Run on one ad, compare hidden against visible comments | Platform pages say nothing of it |
| Same video [S] | Tower Cut keyword filters can hide self-promotional links and competitor comments | Add test comments, check | Same |
| Video "STOP Wasting Money on TikTok Ads" (2026) [S] | Select Placement and uncheck Global App Bundle and Pangle to run TikTok only | Inspect ad group placement and delivery report | No official fact cited here confirms |
| Video "The NEW Way To Run TikTok LEAD Ads" [S] | Test 3 to 5 creatives, 7 optimal | Run 3 versus 7 creatives, compare cost per lead | Partly: platform says at least 12 videos a month for Smart+ or GMV MAX |
| Same video [S] | Lead ad CTA options are Learn More, Apply Now, Chat with us today, Sign Up, Contact Us, Book Now, Interested | Check the CTA drop-down | No platform page found here lists them |

Sources: F1319–F1323

## 5. What is not known

- The spend amount at which business verification becomes mandatory is not given in the pages found; they say it varies by country or region and is the threshold set for your market, stated in the notification you receive. Check Ads Manager for your account.
- The default maximum number of ad accounts a Business Center can create varies by center type; the numbers were not found.
- The list of countries where ad accounts can be created self-serve is on a platform page; it was not captured here.
- The pages do not give one definition of Ads Manager, or a full side-by-side table of Regular, Standard and Enterprise abilities.
- Permission names differ between pages ("Only show as ads" and "Show through ads only"; "in ads" and "as ads"). Treat them as the same setting.
- The limits on active campaigns and ads are not known (only 50 ads per ad group is stated); the base quota of active ad groups is in the section on ad account limits above.
- Whether the $50 campaign and $20 ad group minimum budgets apply to every objective, market and currency; no page found says.
- What the primary media agency designation changes in practice; pages explain how to set it, not its consequences.
- The status label shown for an ad group over the simultaneous-delivery limit; the page describes the meaning without naming it here.
- One consistent learning phase threshold: help pages give 50, 40, 25 or 20 results depending on context and say which; none is stated as the rule for every campaign type (see the statement in section 2.5). The Learning Phase page, June 2026, gives only about 25 results or 7 days, and it is not the page that gives the 50.
- Whether the Smart+ Bid Protection day rules are the same across programs: they are not (compared on 2026-12-18; section 2.7 above and [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md)). Still not stated: how many manual bid changes void a day on the Sales page, and whether bid changes void a day on the lead and app installs pages, which do not list them. (Sources: F1368, F1365, F1366)
- Two TikTok pages name the same toggle differently (TikTok Shopping Status in the FAQ, Storefront Status in the Product tab steps); not resolved.
- What "CST" stands for on the support-contact help page.
- The per-ad creative and text limits of a Smart+ ad built in Ads Manager (see the video table).
- Web value-based optimization unlocks after at least 20 attributed unique complete payment events with value and currency in any 7 consecutive days [M] (F1374); app VBO for in-app purchases needs at least one unique purchase event with value in the last 365 days [M] (F1373). No page found gives numeric event-count thresholds for Retention Optimization.
- The platform's pages differ on learning: CPA becomes steadier after about 50 conversions, while another page says you need enough budget to get 10 conversions. The 10 is a budget remark, not a stated exit count; no page reconciles them.
- No platform page found states the formulas for CTR, CPC, CVR, CPM or frequency; the formulas here are standard ratios, and some tools use other denominators (for example CVR over impressions).
- The two ROAS ad-credit formulas for bid protection (with and without the 1.2 factor, and the 1.3 versus 1.33 billing-ratio rounding) come from different pages and no page reconciles them. A third formula, on the IAA tROAS page (October 2026), is actual spend minus 1.2 times expected spend; on the app page's ROAS example it pays 10 against 25 for the app page's formula [M] [I]. (Sources: F1366, F1367)
- No page found states whether Budget Manager caps include credit-funded spend (the $300 recommendation implies they do), or whether a monthly cap resumes ads automatically at the start of the next month.
- Vendor benchmarks conflict: median CPA is $32.74 in one Triple Whale-based article, $15.78 in a Triple Whale page, and clusters from $3.75 to $10.10 in a third vendor's data. Triple Whale material also disagrees on the 2025 ROAS direction. Samples, periods and regions are inconsistently stated, and one page's stated period (to Oct 2026) is later than its date. One article gives two values for Convenience Services CPA ($0.14 and $0.13).
- The platform publishes no cross-industry benchmark of its own in these sources.
- Two creator videos differ on whether the SPC age exclusion is under 12 or under 18; no platform page found settles it.
- No page found says how the Account Optimization Score is calculated or weighted; only that it tracks best practices, and the ROAS link comes from client testing that may not match yours. Who is eligible for Account Optimization recommendations is not stated.
- The bulk import size limit is given as 2 MB and "listed with a 500-row limit"; the pages do not say which is enforced or whether they apply in all regions.
- The number of dedicated iOS campaigns per app is stated as 15 (with 5 ad groups per campaign) on one page and as 30 in total (15 for TikTok placement) on another; see module 09 section 2.7 and module 22. [M] (F1375, F1376, F1377)
- Which three e-commerce events were added to the Pixel in December 2020 is not stated.
- Showtimes allowlist criteria and Smart Bid Protection eligibility are decided by TikTok and not published.
- Mini Games protected-data access is available only for the U.S. launch [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-develop-tiktok-mini-games?lang=en)).
- Whether rule checks and notification times pause during daylight-saving shifts beyond the "stays aligned to UTC" statement is not described.

## 6. Check yourself

1. A colleague says you cannot run TikTok ads without a Business Center. Is that right, and what is the practical catch if you skip one?
   **Answer:** No. The platform's pages say the Business Center is optional: an individual user can create a standalone ad account, and it can be linked to a center later. The catch is that a standalone ad account cannot use a center's shared assets. A creator video claiming a three-part setup is required is contradicted by the platform's pages.

2. What is the difference between an ad account and a TikTok account, and why does a Spark Ad need both?
   **Answer:** The ad account pays and reports. The TikTok account is the profile the ad appears from. Delivering from a TikTok account needs it linked to the ad account, and Spark Ads need both "Existing posts" and "Publish and manage new videos" permissions on.

3. You want to test two videos against the same audience, then two audiences with the same video. How do you build each test?
   **Answer:** Two videos means two ads in one ad group, since ads in an ad group share targeting and budget settings. Two audiences means two ad groups, because audience targeting is decided at ad group level.

4. A contractor only needs to pull reports, and a media buyer needs to build and edit ads. Which ad account permission does each get, and why not Admin for both?
   **Answer:** The contractor gets Analyst, which can view ads and performance and access reports but cannot create or edit ads. The media buyer gets Operator, which can create and edit ads and manage audiences. Only Admin can manage ad account settings, and giving less than Admin limits damage if a login is compromised.

5. Using spend $1,000, 200,000 impressions, 3,000 clicks and 60 purchases, what are the CPM, CTR, CPC and CPA, and how are they linked?
   **Answer:** CPM is $5.00, CTR is 1.5%, CPC is about $0.33 and CPA is $16.67. They link as CPM = CPC x CTR x 1,000 and CPA = CPC / CVR, where CVR is 60 / 3,000 = 2.0%.

6. A campaign has a weak CPA. Which three places can the problem come from, and which metric points to each?
   **Answer:** Expensive impressions (CPM), too few clicks (CTR) or too few purchases after the click (CVR).

7. Ad A reaches 50,000 people, ad B reaches 40,000, and 10,000 saw both. What is the campaign's reach, and why is it not simply the sum?
   **Answer:** 80,000. Reach counts unique people, so the 10,000 who saw both are counted once. Ads Manager removes these duplicates (deduplication) when it totals reach-based metrics.

8. Your gross margin is 40% on a $70 order. What is your break-even ROAS and maximum CPA, and what does a ROAS of 2 mean for you?
   **Answer:** Break-even ROAS is 1 / 0.40 = 2.5, and maximum CPA at break-even is $70 x 0.40 = $28. A ROAS of 2 is below break-even, so each $1 of ads loses money on the first sale, even though 2 can look fine when compared with revenue alone.

9. Your account has a $3,000 monthly Budget Manager cap and your campaigns' budgets add up to more than that. What happens on the 20th if spend reaches $3,000, and how is this different from the ad group quota?
   **Answer:** Every ad on that ad account pauses, even if individual campaign budgets still have room. The cap limits the money the whole ad account spends. The ad group quota limits how many ad groups can be active at once, and it depends on monthly spend tier.

10. You are tempted to edit a new ad group's budget and bid every day. What does the platform advise instead?
    **Answer:** Avoid judging or editing during the learning period, since edits in the first three days may affect passing it. After three days, change one thing at a time and keep each step small: a 2022 blog page says no more than 20% per change, the 2026 About Budget page allows up to 30% for the campaign budget after learning (40% during it), and the smaller figure is the safer one when unsure. Make sure the budget is big enough to produce enough conversions to learn from.

## 7. Connects to

- [01 — System model](01-system-model.md): the auction, delivery, the learning phase and pacing, which explain why the optimization goal, budget and edit rules here matter.
- [02 — Signals](02-signals.md): the Pixel and events introduced here, and how to install, name and verify them.
- [03 — Campaign structure](03-campaign-structure.md): the campaign, ad group and ad levels, with objectives and Smart+ in full.
- [04 — Bidding and budget](04-bidding-budget.md): budgets, bid strategies and scaling rules that build on CPA, ROAS and the budget levels.
- [10 — Measurement](10-measurement.md): attribution windows and why TikTok's numbers differ from other reports, building on the core metrics.
- [07 — Catalog and commerce](07-catalog-commerce.md): catalogs and store connections introduced here.
- [25 — Admin and billing](25-admin-billing.md): payment, credits, verification and credit lines, outlined here.
