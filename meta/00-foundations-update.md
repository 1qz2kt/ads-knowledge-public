# 00 — Foundations: December 2026 update

Verified on: 2026-12-05 · Supplement to [00 — Foundations](00-foundations.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (7 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 0 collects dated and undated changes in accounts, permissions, API access and error codes. Most Meta pages give no date, so check the page before relying on a change. `[M]`
- Section 2.1: ads on Threads need an Instagram-associated, Instagram-backed or Page-backed Threads account. Threads feed cannot be bought alone and must be chosen together with Instagram feed or Facebook feed. `[M]`
- Section 2.1: an ad from an Instagram account with no Facebook Page can run only in Instagram placements, and Instagram search results video ads return error 100 (subcode 5234001) where they are not yet available. `[M]`
- Section 2.3: the questions the module left open about system users, partners and two-factor authentication are now answered. System user limits depend on the app's access level, and partners working for a client use a Business Integration System User token. `[M]`
- Section 2.3: API access has three separate failure states (subcodes 5258001, 5258002 and 5258003), each fixed in a different way in the App Dashboard. `[M]`
- Section 2.6: Meta now publishes two MCP servers, one for ads and one for developer tools (beta). Only Employee-role system user tokens work with the ads server. `[M]`
- Section 2.6: the Content Lists API and Managed Partner Ads are new programmes around partnership ads and marketplace sellers. `[M]` `[I]`
- Section 2.10: new targeting rules (removed options, under-18 limits, location settings) and new error codes explain why an ad will not publish. The section also covers rate limits and the rules for social issue, election and political ad disclaimers. `[M]`
- Sections 2.11 to 2.13 are new: Meta Business Agent answers customers on WhatsApp, comes in sales, support, booking and leads examples, and is billed by usage. `[M]` `[I]`
- Section 2.13: the agent budget caps agent usage in tokens or AI turns. With no budget set, usage is unlimited. `[M]`
- Section 2.14: the Conversion Leads app for Salesforce tells Meta what happened to each lead after the form. A Salesforce user without the right permission set fails silently. `[M]`
- Two trade articles from 2026 add practical points on account roles and reinstatement, not yet confirmed by a Meta page. `[S]`

### New terms

- [**Meta Business Agent**](14-glossary.md#meta-business-agent): an automated assistant attached to a WhatsApp Business phone number that answers customers from the business's own information and calls the business's systems through connector tools. `[M]` `[I]`
- [**agent budget**](14-glossary.md#agent-budget): a ceiling on how much the agent may be used, counted in tokens or AI turns over a time window. It is not an Ads Manager budget. `[M]`
- [**MCP server**](14-glossary.md#mcp-server): a service that lets an AI assistant call another product's functions on your behalf instead of you clicking through screens. `[M]` `[I]`
- [**Content Lists API**](14-glossary.md#content-lists-api): the programming interface for lists of content kept in the Partnership Ads Hub. `[M]` `[I]`
- [**Managed Partner Ads**](14-glossary.md#managed-partner-ads): a programme in which a marketplace runs ads on behalf of its sellers. `[I]`
- [**Conversion Leads app**](14-glossary.md#conversion-leads-app): a free add-on installed inside Salesforce that reports what happened to each lead so the ad system can learn which leads become customers. `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
Module 00 describes how a Meta advertising account is organised and what a beginner can place in it. The table below lists what Meta's own pages now say that the module does not, grouped by theme. Most Meta pages give no date for a change; where none is given the row says "undated, as of December 2026" and the reader should check the page before relying on it. An **API** (application programming interface) is a way for one program to send instructions to another; the Marketing API is the one tools use to build and manage ads without opening Ads Manager. An **error code** is a number the API returns when it refuses a request; Meta says to write error handling against the code and not the description text, because the text can change without notice `[M]`.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 21 April 2025 (deprecation date, announced for v22.0 first) | The InstagramUserID endpoint is deprecated in v22.0 and for all versions from this date; use IGUserID instead. Old code that still calls it will stop working. | 2.3 The assets and how they relate (Instagram profile as an asset) | `[M]` |
| 29 January 2026 | Threads accounts created after this date must be added to the business portfolio by hand and are then managed like other account types. | 2.3; 2.1 below | `[M]` |
| From API v27.0 (version date not given on the page) | Meta may switch on `product_extensions` by default for ads whose creative does not set it. Product set name, description and rank are display values and should not drive program logic. | 2.1 and 2.6 (what an ad shows) | `[M]` |
| Undated, as of December 2026 | Location targeting now reaches people who live in or were recently in the chosen places, so the `location_types` setting must be removed from requests (error 1870199). | 2.1 (who sees an ad) | `[M]` |
| Undated, as of December 2026 | Several detailed targeting options can no longer target people under 18 worldwide, under 20 in Thailand or under 21 in Indonesia (errors 1870165 and 3858064). Some detailed targeting options are removed outright, or removed for use as exclusions (error 2446394). Several behaviour-based targeting categories are deprecated and ad creation that uses them fails (error 100, subcode 1487694). Connection targeting is being deprecated and connections must be removed before a campaign can be published (error 1870088). Audiences disabled because inactive accounts shared them block use of the targeting (error 1870065). | 2.10 Ad review and delivery statuses (why an ad will not publish) | `[M]` |
| Undated, as of December 2026 | Store visits optimisation can no longer be chosen for ad sets; use reach or store sales optimisation (error 2446712). The 191x100 image crop key is being removed from the newest Ads API version; use 100x100 (error 2490085). | 2.6 A tour of Ads Manager (optimisation and creative settings) | `[M]` |
| Undated, as of December 2026 | An ad fails when its post has been removed or cannot be viewed by the account (error 2490155), or when the chosen post type is unavailable (error 2446289). | 2.10 | `[M]` |
| Undated, as of December 2026 | Account standing: error 1404163 means the account is no longer allowed to advertise, so it cannot run ads, manage advertising assets or create ad or business accounts. Error 10 means the app lacks permission for the requested action. | 2.10; 2.3 | `[M]` |
| Undated, as of December 2026 | API access has three separate failure states, each with its own fix in the App Dashboard (the page where a developer manages an app): disrupted (error 200, subcode 5258001) is fixed by completing the Data Use Checkup; deactivated (subcode 5258002) by completing the Data Protection Assessment; and reactivating deactivated access (subcode 5258003) by completing developer registration at developer.facebook.com. | 2.3 (who can connect a tool to the account) | `[M]` |
| Undated, as of December 2026 | Token and permission errors: HTTP 403 with code 200 means the access token lacks `ads_read` or `ads_management` on the ad account; error 5014018 means the ad account is not visible to the token or the caller lacks permission; a 404 `notAvailable` on the Content Lists API means the API is off for the business, or the list is missing or belongs to another asset; a 401 means the token is missing, invalid or of an unsupported type. | 2.3 | `[M]` |
| Undated, as of December 2026 | The performance and recommendations history API rejects a requested window longer than 45 days (error 5014022). Endpoint-specific validation errors come back as error 100 with a subcode. | 2.6 (reporting) | `[M]` |
| Undated, as of December 2026 | Video ads for the Instagram search results grid are still rolling out; an account that is not yet eligible gets error 100, subcode 5234001, and retrying does not change that. | 2.1 below | `[M]` |
| Undated, as of December 2026 | New two-factor rules: people who have not set up two-factor authentication are prompted to do so the next time they open the business portfolio; people who manage Pages or ad accounts through a third-party app are asked for a verification code at their next sign-in from that app. | 2.3 (adding people) | `[M]` |
| Undated, as of December 2026 | Disclaimers for ads about social issues, elections or politics: the information given for authorisation stays in the Ad Library for seven years (the disclaimer information too, unless the physical address and postcode are masked); in selected countries only the name of the person or organisation appears on the disclaimer; turning off two-factor authentication disables disclaimers and ads and revokes authorisation; ads are taken down if the websites, phone numbers, emails or addresses on a disclaimer are invalid or unavailable; and if a sole disclaimer owner leaves the Page, loses the Page admin role or loses authorisation, another Page admin can claim the disclaimer. Applicants are usually told the decision within 48 business hours, and authorisation can be revoked if Meta finds the advertiser no longer holds an active licence. | 2.10; see also 13-policy-privacy-update | `[M]` |
| Undated, as of December 2026 | Brand suitability and content-type exclusion settings are rolling out gradually and may not be visible yet. Once set on an ad account they apply automatically to ads people create in it, including with Advantage+ placements, and current campaigns with less restrictive settings have delivery reset to the account setting. At account level "Limited" greys out the Expanded and Moderate filters for the ad set; "Moderate" greys out Expanded. Meta says the controls cannot guarantee that all content and publishers meet an advertiser's standards. | 2.6 and 2.9 (settings that live at account level) | `[M]` |
| Undated, as of December 2026 | Billing: PayPal can pay for ads only if the ad account uses automatic billing; some advertisers can have both automatic billing and available funds on one account; an outstanding balance is charged to the default payment method. | 2.9 Budgets and billing basics | `[M]` |
| Undated, as of December 2026 | Ads Manager selects the ad account for you if you have only one; the account drop-down lists the ad accounts and business portfolios you can reach with full or partial access; not every Ads Manager feature exists on mobile; boosting an Instagram post without a Facebook account gives access to fewer ad account features and settings; some features unlock only after an advertiser meets requirements, to prevent abuse. | 2.6 | `[M]` |
| Undated, as of December 2026 | Changes made by Meta's ad review system, or by someone since removed from the ad account, appear in the account's change history under "Meta"; this includes changes of pending review status. | 2.10 | `[M]` |
| Undated, as of December 2026 | New tools around the ad account (explained in later parts of this supplement): an MCP server (a connector that lets an AI assistant read or change Meta data through a standard protocol) is rolling out gradually and may not be available to every account; its Read scope gives read-only access to app configuration, App Review, compliance, API usage and webhook data. Meta Business Agent has a budget object, called an agent budget (a spending cap for the agent), with date rules described below. | 2.11–2.13 | `[M]` |
Sources: F8, F10, F11, F13, F14, F19–F24, F26–F31, F33–F42, F43, F56–F59, F61, F62–F72, F74–F77, F79–F82, F102, F129, F130, F142

#### Fixing common errors (what the changed rules mean in practice)
- **Read the code, not the words.** Meta tells developers to branch on the error code because description text can change without notice `[M]`.
- **Targeting errors are rules, not glitches.** Errors 1870165, 3858064, 2446394, 1870088, 1870065 and subcode 1487694 each report that a targeting option was removed or restricted. Retrying cannot fix them; the option has to be removed from the ad set `[M]`.
- **API access states, in order of severity.** Disrupted access (5258001) is fixed with the Data Use Checkup; deactivated access (5258002) with the Data Protection Assessment; reactivation after deactivation (5258003) with developer registration `[M]`. A tool vendor's integration stopping for these reasons is not an account problem.
- **Agent budget dates.** For Meta Business Agent, a campaign budget has a rolling time window. If you set `start_date` you must also set `end_date`, and the span from start to end must not be longer than the window, or the request is rejected. Leave both out to cap only the rolling window `[M]`.
- **Catalog and agent tokens.** An agent API call returns 401 when the token is missing, expired or lacks the `whatsapp_business_messaging` permission; the `detail` field of an error often names the failing field and should be read first `[M]`. Product catalogs for Meta Business Agent are managed in Meta Commerce Manager, because the direct catalog API is deprecated `[M]`.
- **Partner (seller) calls.** Updates to a seller's configuration in Managed Partner Ads (a collaborative-ads arrangement in which a partner manages ads for a seller) must use the access token of that seller's own child Business Manager. Deletion fails with error 1800007 (subcodes 2310162 or 2310163) when the business or vendor ID is not a managed partner, and with 1800008 (subcode 2310164) when your business does not manage that partner `[M]`.
- **Capacity.** If a Content Lists API request goes over the capacity limit it fails with a 409 error and nothing is saved `[M]`.
- **Hidden system user.** The system user that Facebook Business Extension creates is hidden in Business Manager but still exists behind the scenes; do not assume its absence from the people list means it is gone `[M]`.
Sources: F2, F9–F11, F15–F19, F22–F24, F27–F30, F37, F38, F45–F50, F44

### 2.3 The assets and how they relate
**Module section:** [00 — Foundations, section 2.3](00-foundations.md) · **What changed:** new rules (system users, partner sharing, two-factor authentication, three kinds of Instagram identity, Threads identity, removal of people) that the module lists as not answered

The module's section 2.3 lists the assets and the three ad account roles, and says in its "What is not known" list that roles for Pages, Instagram accounts, partners and system users are not answered. The platform's pages now answer most of that. Nothing below contradicts the module; it adds the rules around people, partners, non-human users and Instagram identities.

#### How access is layered: portfolio first, then asset
A person's access to a **business portfolio** (the container that holds a business's Pages, ad accounts and other assets) works through two layers of permissions: access to the portfolio itself, and access to each asset inside it `[M]`. **Full control** means permission to manage all settings, access, billing and assets in the portfolio `[M]`. This matters because many actions are open only to people with full control, as the table shows. Where an ad account is not in a portfolio and its permissions are managed in Ads Manager instead, the pages ask for admin permissions in place of full control `[M]`.

| Action | Who can do it | Where the platform says so |
|---|---|---|
| Add a partner to the portfolio; share assets with a partner | Full control of the portfolio | Partners pages `[M]` |
| Remove a partner (such as an agency) | Full control | Remove-partner page `[M]` |
| Remove a person from the portfolio | Full control; a second full-control person may have to approve it under Requests in Settings | Remove-person page `[M]` |
| Edit or remove other people's permissions | Full access to the portfolio; full access to one asset alone is not enough | Permissions page `[M]` |
| Turn the two-factor requirement on or off | Full control | Two-factor page `[M]` |
| Request access to a Facebook Page by entering its URL | Full control | Page-access page `[M]` |
| Apply a publisher block list (a list of sites or apps where ads must not appear) at business level | Full control | Block-list page `[M]` |
| Edit an ad account's payment method | Full control of the ad account (in a portfolio) or admin (managed in Ads Manager) | Payment page `[M]` |
| Download receipts | Full control of the ad account (in a portfolio) or admin (managed in Ads Manager) | Receipts page `[M]` |
| Deactivate an ad account | An advertiser with full access to the ad account or the portfolio, in the Business payments section of Ad account settings | Deactivation page `[M]` |
| Subscribe to an automated rule | Admin on the ad account and full control of the owning portfolio | Automated-rules page `[M]` |
| Remove or change another person's role through Ads Manager settings | Only a direct admin on the ad account | Ads Manager roles page `[M]` |
| Apply brand suitability controls to an ad account | Full control or basic access to the portfolio | Brand-safety page `[M]` |

Sources: F354–F355, F362–F363, F365–F367, F374–F375, F384, F396, F402, F405–F407, F416–F417, F449, F452, F455, F502, F518–F519.

**Assigning access to an asset.** Most business assets can be assigned only by someone with full access to the portfolio `[M]`. For Pages, Instagram accounts, WhatsApp accounts, commerce accounts and catalogues, a person with full access to that asset can assign it to people already in the portfolio `[M]`. The asset must be in the portfolio first `[M]`. You can start from the person or from the asset, and you can assign to someone already in the portfolio or while adding them `[M]`. The module's rule about partner-shared assets is confirmed, with one addition: when a partner shares an asset with you, the permissions the partner assigned can stop you giving someone full access to it `[M]`. A business that has lost full access to its own portfolio can submit a request to regain it `[M]`. Meta suggests two-factor authentication to protect the portfolio and its assets `[M]`.

The two pages above (full access to an asset lets you assign it; full access to an asset alone does not let you edit people's permissions) are consistent only if assigning and editing are different actions. The pages do not say so in those words; see "What is not known".

**Changing or removing a person, step by step** `[M]`:
1. Open Settings in Meta Business Suite for the portfolio, then People. If People is not visible, you probably lack full access.
2. Click the person's name. If the name is not listed, add them to the portfolio first.
3. To change portfolio permissions, click Manage in the Business portfolio access section, then Save. To change one asset's permissions, click Manage to the right of the asset, or use the Accounts section of Settings.
4. Removing a person from the portfolio needs full control; it ends their access to the portfolio and to the assets they reached through it. If another full-control person must approve, they do so in Requests in Settings. (The pages found do not list the click path for removal.)

For an ad account that is managed in Ads Manager, a direct admin opens Ad account settings, finds the person in Ad account roles and selects Remove user. If the button reads Open business settings instead, removal has to be done in business settings `[M]`. Your own role appears in the same Ad account roles section `[M]`. Asset permissions can be updated at any time, and if an unrecognised change shows in an ad's history, the pages say to check the ad account's permissions `[M]`.

Sources: F384–F388, F370, F412, F414, F416–F426, F434–F442, F452–F455.

#### Partners: giving an agency access
A **partner** is another business portfolio, such as an agency, that you give access to some of your assets (or that gives access to you). Adding a partner gives it access to the assets you assign, such as Pages, Instagram profiles and ad accounts `[M]`. Rules and steps:
- Only a person with full control can add partners or share assets, and the partner must have its own portfolio `[M]`.
- Two-factor authentication must be on for your portfolio first; sharing may need approval from another full-control person, and the person sharing may also need finance access, depending on the permissions shared `[M]`.
- You need the partner's **business portfolio ID**. The partner finds it in Settings in Meta Business Suite, under Business portfolio info; it is shown below the portfolio name `[M]`. If your partner asks for yours, it is in the same place `[M]`.
- **Partial access** gives the partner permission only for tasks you choose, such as creating content, managing ads or responding to messages, and the partner can then give its own people only those tasks `[M]`.
- You can also ask a partner to share its assets with you: in Settings, enter the partner's email address and portfolio ID, choose asset types and permissions, and click Next. The partner picks the specific assets and permissions, and may approve, deny or change what is shared. The request's status shows in the Partners tab of Settings `[M]`.
- Both businesses can see shared assets in the Settings of their own portfolios `[M]`.
- To remove a partner: Settings, Partners, Options (top right), Remove from business portfolio, then Remove partner. If Partners is not visible you probably lack full control `[M]`.
- A request by another business to access your Page appears in the Pages section of the portfolio settings. Accepting it gives that business access to your Page. Deny a request from a business you do not know; Meta states that Facebook never asks for Page access and that business verification never needs it. Add more than one admin to a Page so you can regain access if you lose yours `[M]`.
- If an agency runs your account, it needs permissions across your Instagram account, Facebook Page and ad account `[M]`.

Sources: F356–F358, F374–F383, F396–F401, F403, F461–F471, F502–F508, F521–F523, F530.

#### Two-factor authentication for the portfolio
**Two-factor authentication** (a second proof of identity at sign-in, beyond the password) can be required for a portfolio. Only people with full control can turn the requirement on or off, in the Business options section of Business portfolio info `[M]`. Two options exist: Admins only, which applies to people with full control, and Everyone, which applies to every person with any level of access `[M]`. Everyone it applies to must first set up two-factor on their personal Facebook account before they can access the portfolio `[M]`. It must also be on before you can add or share assets with a partner `[M]`. The module already lists not meeting two-factor requirements as a trigger for restrictions; the pages found do not say what happens to a person who has not set it up, beyond that they must set it up before accessing the portfolio.

Sources: F379, F406, F408–F411, F465.

#### System users: accounts for software, not people
**System user** (an account that represents software rather than a person, used for integrations that call Meta's APIs, the programming interfaces that let software act on Meta's tools). The module said how system users work was not answered; the pages now say:
- System users are not available to every business. To add one you must own a Facebook app associated with your portfolio `[M]`.
- To add one: Settings in Meta Business Suite, Users tab, System users, Add new system user, give it a name, Create system user, assign assets (Pages, ad accounts, catalogues), choose the app and permissions, then Generate token. Every new system user needs its own newly generated token `[M]`.
- There are two kinds. An **admin system user** can create system users, add accounts and assign permissions; because it holds the most permissions, its token must be guarded most carefully and it should be used only for administrative actions. **Regular system users** receive access to specific assets, can reach only the assets they were given, and should make most API calls. Create one regular system user per type of access needed `[M]`. The reason given is that a compromised regular token then has limited reach `[M]`.
- A system user token does not expire and is not tied to one employee, so it keeps working when staff leave the business; for the same reason it must be stored securely and never shared in plain text `[M]`.
- Task levels a system user can hold on an asset: MANAGE, CREATE_CONTENT, MODERATE, ADVERTISE and ANALYZE `[M]`. Give a system user only the permissions actually required `[M]`. An unsupported combination of tasks is rejected with error 100 subcode 1752129 `[M]`.
- The number of system users you can create depends on the app's access level: Development 1 regular and 1 admin, Basic 3 and 1, Standard 10 and 1 `[M]`.
- A temporary user (for debugging, in the Signals Gateway product) is invited from the Users section; it needs the Account Expiry option and an expiry date, and loses its permissions on that date `[M]`.

Partners working on a client's behalf use a **Business Integration System User (BISU)** token instead of the client's own system user `[M]`.

Sources: F163, F166, F168–F170, F172–F173, F177, F188, F209–F212, F311, F323, F404, F443–F448, F493–F501.

#### Instagram identities in advertising
The module says an Instagram professional account can run ads and that connecting a Page is recommended. The developer pages describe three ways an ad can carry an Instagram identity, and the differences explain several errors.

| | Business Manager Instagram account | Page-connected Instagram account | Page-backed Instagram account |
|---|---|---|---|
| What it is | An Instagram account claimed in the portfolio | An Instagram professional account connected to a Facebook Page | A stand-in Instagram identity that uses the Page's own name and picture |
| Needs the advertiser to own an Instagram account | Yes `[I]` | Yes `[I]` | No |
| Needs a Business Manager | Yes | No | No |
| Can add posts (with an app) | Yes | Yes | No |
| Can run ads with a user-owned ad account | No | Yes | Yes |
| Can run ads with a business-owned ad account | Yes | Yes | Yes |

`[M]` Further rules:
- **Page-connected.** The Instagram account must have a profile image and cannot be private. A Page can have only one page-connected account and only one page-backed account. Anyone with the advertiser role on the Page can run ads for it, with no role on the Instagram account itself. In the ad creative the account can be used only with its own Page. Its ID is not shown in Page Settings, so it must be fetched through the API `[M]`.
- **Page-backed.** It copies the Page's name and picture and updates when the Page changes. You cannot log in to it, and cannot post or comment as it. It needs at least the advertiser role on the Page, but no ad accounts assigned to it. For an ad account not owned by a business, if the Page also has a page-connected account, the page-backed one cannot be used; this restriction does not apply to business-owned ad accounts `[M]`.
- **Business Manager.** Claiming an account needs its username and password. To let an agency run ads, add it as a partner using its business ID. An ad account from one client's business cannot be assigned to an Instagram account owned by another business, even if you are admin of both. Anyone who can run ads on an assigned ad account can run ads on the linked Instagram account. Permissions go through the connected Page or business, not the Instagram account itself `[M]`.
- **Instagram ads without a Page.** Through the API an ad creative can use an Instagram account alone: it sets the Instagram user ID and omits the Page ID, and it must include one or the other. Page-related fields (such as page_id and object_id) are then not returned when the creative is read. If the ad set also targets Facebook, creating such an ad returns an error `[M]`.
- **Connecting an Instagram account to a Page** (in Instagram: Edit profile, Page under Public business information, Connect or create) needs full control of the Page. The Instagram account must be in the same portfolio as the Page, and an Instagram account can belong to only one portfolio at a time, so it must first be removed from any other. Once connected, anyone with access to either asset can manage both, and posts can be shared to Facebook only through that Page. A personal account must be switched to professional during linking. Disconnecting (Page, then Disconnect Page) may cancel an active Meta Verified subscription linked to the account `[M]`.
- **Changing the connected Facebook profile.** When an ad is created from an Instagram business profile, Instagram uses the connected Page to find the linked ad account. Switching the Facebook profile connected to the Instagram profile can cause permission errors. The profile used must manage a Page on which it has admin permissions, and those permissions decide which Pages can be connected `[M]`.
- Related errors: error 1815199 (the ad account has no access to the Instagram account; assign it first or use an authorised one), error 1885029 (the ad's Page does not match the Page tied to the promoted object), and error 2238055 or 2446149 (a creative spec contains two conflicting Instagram fields) `[M]`.

Sources: F213–F225, F226–F235, F236–F259, F307–F308, F312, F428–F433, F472–F485.

#### Threads ad identity
Ads can also run as a Threads account. An Instagram account can be linked to only one Instagram-associated Threads account and one Instagram-backed Threads account in the portfolio. Instagram-associated Threads accounts created before 29 January 2026 were added to the portfolio automatically, with the same access managed from the Instagram account `[M]`. To run Threads ads through an Instagram account you need at least the Advertiser role on the linked Page; Manager or Content Creator also work `[M]`. A Page-backed Threads account should be used only when the same Page uses a Page-backed Instagram account for Instagram ads, and its ads are blocked if that Instagram account cannot run Instagram ads `[M]`. Using a default Threads profile in ads also requires an Instagram profile or Facebook Page in the same portfolio with ad access; with several, you choose from the drop-down in the Identity section (Use Instagram account or Use Facebook Page) `[M]`. Apps need pages_read_engagement for Page-backed Threads accounts, and ads_management or ads_read if the user got the role through Meta Business Suite `[M]`.

Sources: F275–F282, F514–F516.

#### Ad account housekeeping
- Closing an ad account does not remove it from the portfolio `[M]`. If you reach a per-person or per-account limit, remove yourself from unused ad accounts, or have a full-control person remove your access `[M]`.
- A payment method must be added to the ad account before an ad can be published in Ads Manager or Business Suite `[M]`. In some countries the ad account's business country and currency must match `[M]`.
- A new portfolio or ad account may not have all advertising features at first; without your own Page you need an admin, editor or advertiser role on someone else's, and you do not need a Facebook account to boost an Instagram professional account post for the first time. To add ad accounts, create them in the portfolio or add existing ones in Meta Business Suite `[M]`.
- The business asset drop-down in Ads Manager switches between portfolios and ad accounts; if an ad account cannot be found by name or ID, check that the right portfolio is selected `[M]`. The Account overview page shows the opportunity score and guides new users through setup `[M]`.
- A catalogue and the pixel or app that feed it must be in, or shared with, the same portfolio `[M]`.
- Meta is gradually moving people to Meta Accounts, so account settings may appear under Accounts Centre or Meta Account settings `[M]`.

Sources: F345–F347, F360, F371–F373, F389–F390, F415, F427, F457–F460.

#### Authorisation for issue, electoral or political ads
Running these ads needs a Page admin or advertiser role (or a Page admin to complete authorisation) and at least one Page admin with confirmed identity; a notarised form downloaded from the Meta identity page is accepted `[M]`. Only the Page admin can create or edit disclaimers for a country; advertisers can use existing ones `[M]`. A "Paid for by" disclaimer can show the organisation or Page name; Meta encourages co-owners; a disclaimer stays active if its creator loses admin permissions `[M]`. Instagram authorisation is needed only when the Page and Instagram names differ, and is found in Page setup under Issue, electoral or political ads, where you can explain the difference or rename one to match `[M]`. Ad accounts where you are advertiser or admin appear automatically for linking, and several can be selected; others need their ID numbers; Reset linked ad accounts clears the links `[M]`. The policy rules themselves belong to [13-policy-privacy](13-policy-privacy.md).

Sources: F348–F353, F391–F395, F486–F492, F510–F513.

#### Developer-side access: tokens, Business Agent, partner programmes
These rules matter if software acts on the account. Each is stated briefly; setup detail for Meta Business Agent is in sections 2.11 to 2.13.
- **Ads MCP server** (a connection point through which AI tools call Meta's ad functions `[I]`). You sign in with OAuth using a Facebook or Meta Managed Account and approve permissions, with no manual token setup; or you generate a user access token with the Graph API Explorer or your own OAuth flow. The same permission list applies to user and system user tokens, and extra permissions (ads_management, catalog_management, business_management, pages_show_list, instagram_basic) unlock more tools `[M]`. For Meta's developer-tools connector, any Business Portfolio action needs the optional business_management scope; if declined, portfolio listings return empty and linking or creating portfolios fails while other tools still work. Creating an app and creating a portfolio are each limited to 15 calls a day, and a new app starts in development mode with no use cases and no portfolio `[M]`.
- **Meta Business Agent calls.** Calls need a system user token or BISU token carrying whatsapp_business_messaging (and whatsapp_business_management on the usage-guide pages) `[M]`. When creating the system user in Meta Business Suite, select the Admin role; grant it access to the WhatsApp account and the Messaging account separately, since one grant does not cover the other `[M]`. The entity_id must be the WhatsApp Business phone number ID, not the phone number or an account ID; using the account ID returns a 400 error `[M]`. Thread control calls use X-API-Version 1.0.0 (header optional), while other calls use 2.0.0 `[M]`. Solution Providers need Advanced access for business_management through App Review `[M]`. Some endpoints need extra Meta-granted access beyond both permissions; contact Meta if data stays empty `[M]`.
- **Managed Partner Ads** (a collaborative-ads programme in which a parent business, such as a marketplace, onboards sellers who then advertise `[I]`). Onboarding creates a child Business Manager, a Facebook Page and an ad account for the seller. Lookup calls use an admin system user token of the parent; only an onboarded child can obtain a child system user token, which then serves all ad calls. Deleting a seller disables its ad account and removes assets created at onboarding; it needs Business Admin, Manage Credit and App Developer permissions. Page errors: 1800301 (invalid URL for the partner), 1800302 (the Page must belong to the partner, not the marketplace), 1800303 (the Page is already linked to another partner) `[M]`.
- **Content Lists API** (lists of Facebook or Instagram content for partnership ads, owned by a Page or Instagram account `[I]`). Each request names a brand asset with fb_page_id, ig_user_id or both; both must then be linked. Supported tokens are user, system user, business person user and delegated Page user tokens. Facebook content needs facebook_branded_content_ads_brand; Instagram content needs instagram_branded_content_ads_brand with instagram_basic. A list created with a Page ID belongs to the Page; with only an Instagram ID it belongs to that account. Pages default to 25 lists and may return fewer items. A 403 noAssetPermission means a missing permission on the asset; composite PAGE_ID_POST_ID values fail with invalid_content_id `[M]`.
- **Commerce partner onboarding** (On Behalf Of, OBO): the partner and client Business Managers are linked so the partner can create one system user for the commerce integration; the client can remove the connection, or revoke the system user, from connected-apps settings or by API. Tokens are stored securely; the page token serves Order Management and Finance Reporting `[M]`.
- **Conversion Leads app for Salesforce.** Custom admin profiles need CRUD access to User External Credentials, which the app cannot grant. There is no Disconnect button: use Reconnect to change portfolio or datasets, or uninstall to remove the connection `[M]`.
- **Ads webhooks.** Subscribe to ad_account fields, then connect each ad account. A user who uninstalls the app revokes their token, which then cannot remove the subscription, and unsubscribing disconnects the app for the whole account `[M]`.
- **Other API errors on roles:** error 100 subcode 33 (the token is not a system user on the ad account owning a Custom Audience); error 2654 subcode 1713092 (no write permission on the ad account to create an audience); error 200 subcode 5258004 (app archived: unarchive it on My Apps) `[M]`. Uploading videos to business accounts is not yet supported, including with a business system user `[M]`.

Sources: F156–F159, F175, F177, F187–F201, F205–F207, F260–F274, F283–F286, F292–F302, F303–F305, F314, F316–F321, F322–F344.

### 2.6 A tour of Ads Manager
**Module section:** [00 — Foundations, section 2.6](00-foundations.md) · **What changed:** new features (tools that sit beside Ads Manager)

The module's tour describes the Ads Manager screen as observed on 30 November 2026. This supplement adds the tools that sit beside that screen: a history of who changed what, a history of the recommendation score, two servers that let an AI assistant work with Meta's tools, and two programming interfaces for partner content and partner-managed ads. All of it is as of December 2026, and the pages describing it say some of it is in beta.

#### Activity history and automated rules
**Activity history** is, in plain words, the change log of the account. Precisely, it is a side panel that lists who made each change, what changed and when `[M]`. To open it, select "Activity history" on the right of Ads Manager, which opens the side panel `[M]`. Use it when a number moved and you need to know whether a person (or a rule) edited a budget, audience or ad before the move. The module's tour lists "Automated rules" under the Advertise group of the All tools menu; the rules you have created can be reviewed in a table called "Manage rules" `[M]`. Neither page read says how long history is kept (section "What is not known" below).

Sources: F605, F606, F639.

#### Recommendation-score history
The module mentions the Opportunity score drop-down in the title bar. A separate programming interface, the performance recommendations history API, returns a score over time. Each day can carry a **changelog** explaining why the score changed, but only when the request sets the parameter `get_reason` to true; the default is false, so a plain request returns scores without reasons `[M]`. The page read does not say whether this score is the same one as the Opportunity score in the title bar, so treat the link as unconfirmed `[I]`.

Sources: F805.

#### The ads MCP server
An [**MCP server**](14-glossary.md#mcp-server) is, in plain words, a service that lets an AI assistant (a chat tool or coding tool) call another product's functions on your behalf, instead of you clicking through screens. The abbreviation MCP is used by Meta's pages without being spelled out; it is generally read as Model Context Protocol, which is outside knowledge `[I]`. Meta publishes two such servers: this one for ads, and a second one for developer tools (next concept).

- *Address and sign-in.* The ads MCP server is at `https://mcp.facebook.com/ads` `[M]`. It accepts three kinds of credential: OAuth (the browser sign-in flow in which you approve access), a user access token, or a system user access token `[M]`. A **system user** is a non-human account in a business portfolio that holds tokens for automation.
- *Your own Meta app is optional.* You do not need your own Meta app to use the server `[M]`. If you do use your own app, setup steps come first: add the use case named "Create & manage ads with ads MCP server" to the app, and set the app's redirect URL so it matches the MCP client you chose, in the Facebook Login for Business settings `[M]`. For Claude Code, the connection is made with a `claude mcp add` command that uses your Meta app ID as the client ID `[M]`.
- *Permissions.* At minimum the token needs `ads_mcp_management` plus either `ads_read` (read only) or `ads_management` (read and change) `[M]`.
- *A restriction that surprises people.* Only system user tokens whose role is Employee work with the ads MCP server; tokens from an Admin-role system user cannot access it `[M]`. This is the opposite of the habit of giving automation the highest role, and it is a reason a token that works elsewhere can fail here.
- *Programmatic calls.* Send the user access token in an Authorization header with the Bearer scheme `[M]`.
- *Limits.* No page read gives rate-limit numbers for this server.

Sources: F550–F559.

#### The developer-tools MCP server (beta)
The second server is called the Meta Social Technologies MCP server. It is in beta, so its interface and tool set may change `[M]`. It manages developer apps, not ads. It uses the Streamable HTTP transport (the web connection method MCP clients use) and signs the user in with their Meta developer account through OAuth `[M]`. It does not need a client ID, because it recognises supported clients automatically; the supported clients are Claude Code, Claude Desktop, ChatGPT, Codex CLI, the Codex app, the Cursor app and Cursor CLI `[M]`. To use it you need a Meta account with a developer, admin or tester role on the apps you want to manage `[M]`. If the account has no access, signing in shows the message "It looks like this app isn't available" `[M]`.

Safety behaviour you should know:

- The four tools that make changes ask you to confirm before they act `[M]`.
- Adding a use case to an app grants that use case's privileges and the server cannot undo it, so the tool asks for confirmation first `[M]`.
- The app secret (the password-like key of an app) is never returned by the server; retrieve it from the App Dashboard, which asks you to sign in again `[M]`.
- Creating a Business Portfolio through the server needs the `business_management` scope on all targets `[M]`. The server rejects linking an app that is owned by a different Business Portfolio, because it cannot move apps between portfolios `[M]`.
- Requests are rate limited per app and per user, and exceeding the limit returns a rate-limit error `[M]`. The pages read give no number.
- Scopes (the permissions you granted) are set per app. You revoke them on Facebook under Settings, then Your Activity, then Business Integrations `[M]`.

Decision it drives: before connecting an AI assistant to an ad account, decide which credential type it gets (read-only permission is `ads_read`), and note that every change it proposes is still your responsibility.

Sources: F590–F601, F624, F874.

#### Content Lists API
The [**Content Lists API**](14-glossary.md#content-lists-api) is, in plain words, the programming interface for lists of content kept in the Partnership Ads Hub, the area for ads built from partners' content. The name of the hub and of the documentation folder (partnership ads) suggests lists of creator or partner content, but the page read does not define what a list contains `[I]`. What it does state:

- The API handles only active manual lists; other list types are not returned and cannot be changed through it `[M]`.
- Deleting a list removes it from the API and from the Partnership Ads Hub but does not affect the content itself; later requests for that list return the error 404 (not found) `[M]`.

Practical consequence: if a list you expect is missing from an API response, it may be a list type the API does not handle, not a deleted one `[I]`.

Sources: F570, F571.

#### Managed Partner Ads
[**Managed Partner Ads**](14-glossary.md#managed-partner-ads) is, in plain words, a programme in which a marketplace (a platform hosting many sellers) runs ads on behalf of its sellers. The pages read do not give a one-line definition; this one is assembled from the setup steps `[I]`. The steps show the structure: the marketplace has a parent business and each seller gets a child Business Manager, and the seller metadata call must use the child Business Manager ID `[M]`.

1. *Check eligibility.* Verify with the Seller Eligibility API that a seller is eligible before onboarding `[M]`.
2. *Onboard.* Every marketplace's default template is created during onboarding `[M]`. A template holds the campaign settings applied to a seller's ads. A campaign made from a template gets seller-specific details, a lifetime campaign budget and the Lowest Cost bid strategy; and source campaigns for a custom template must have campaign budget optimisation switched on with the Lowest Cost bid strategy `[M]` (budget and bidding terms are in [04-bidding-budget](04-bidding-budget.md)).
3. *Update.* The update call can change a seller's website URL, email, active ad account or custom template `[M]`.
4. *Delete.* Deletion is asynchronous: you receive an ASYNC_SESSION_ID and use it to check whether deletion has finished `[M]`. It fails while the business has active campaigns, while the partner owes an outstanding balance (pay the invoice first), or while a Page not created by managed partner ads exists (delete that Page first) `[M]`. The exact error codes are in the table in section 2.10.

Sources: F574–F582, F609, F573, F803, F804.

#### What changed for readers of the module
Nothing in the module's tour is contradicted. The module says (section 5) that roles beyond the ad account are not documented in the pages read; the Employee-only rule for MCP tokens above is the first system-user role rule in the sources `[M]`.

Sources: F555.

### 2.10 Ad review and delivery statuses
**Module section:** [00 — Foundations, section 2.10](00-foundations.md) · **What changed:** new rules (error codes, rate limits, authorisation for political and cryptocurrency ads) and one number added (72 hours)

The module explains the review process, the delivery statuses and restrictions. This supplement adds what a reader meets when ads are managed through the API or when the ad is about a regulated subject: the meaning of common error codes, how rate limits work, and the authorisation steps for political and cryptocurrency ads. As of December 2026.

#### Error codes and what to do about them
An **error code** is a number the API returns instead of doing what you asked. Many errors also carry an **error subcode**, a second number that names the exact cause, so read both. Negative error codes are internal Meta errors; check the `error_subcode` to find the real failure `[M]`.

| Code (subcode) | Meaning | What to do |
|---|---|---|
| 1 (99) | Can occur when `level` is set to adset but should be campaign `[M]` | Set the level the report or call expects |
| 100 (3858258) | The image URL could not be downloaded `[M]` | Make the image publicly reachable and not blocked by robots.txt (the file that tells automated visitors what to skip) |
| 100 (1349016) | Invalid idempotency key; no object is created `[M]` | See "Retrying safely" below |
| 100 (HTTP 400) | In the product-defaults preview, an objective value other than the four allowed `[M]` | Use OUTCOME_SALES, OUTCOME_TRAFFIC, OUTCOME_ENGAGEMENT or OUTCOME_LEADS (section 2.13) |
| 200 (1870034) | The Custom Audience terms have not been accepted `[M]` | Accept the terms before creating or editing an audience or ad set |
| 294 | Managing ads needs the `ads_management` extended permission and an app on Meta's allow list for the Marketing API `[M]` | Request the permission and allow-list status |
| 1487990 | The ad account has a limit on archived ad sets `[M]` | Delete some archived ad sets before archiving more |
| 2446347 | An ad built on an existing post should set `use_existing_post` to true, which is the default rule in `asset_feed_spec` `target_rules` `[M]` | Set it in the API request; the setting cannot be changed in the Ads Manager screen `[M]` |
| 2446867 | There is a per-country cap on Advantage+ Shopping Campaigns, reached for the listed countries `[M]` | The pages read give neither the cap nor a way to raise it |
| 2490427 | A rejected ad stays disabled; to enable it, update it and create a new ad `[M]` | Create a new ad (compare the module's route through Request review) |
| 2708008 | Ads about social issues, elections or politics need an authorised ad account user `[M]` | See "Political ads" below |
| 1800002 (2310138) | Managed Partner Ads: a business name does not meet Facebook's name requirements `[M]` | Fix the name |
| 1800004 (2310127) | Managed Partner Ads: invalid partner registration country codes `[M]` | Remove or fix them |
| 1800009 (2310113) | Seller deletion blocked: outstanding balance `[M]` | Pay the invoice first |
| 1800009 (2310134 and 2310135) | Seller deletion blocked: a Page not created by managed partner ads still exists `[M]` | Delete that Page first |
| 1800009 (2310165) | Seller deletion blocked: active campaigns `[M]` | End or remove the campaigns first |
| 1800010 (2310167) | The business has not onboarded to Managed Partner Ads `[M]` | Onboard it |
| 1800304 (2310131) | The selected Page cannot be used with Managed Partner Ads `[M]` | Choose another Page |
| 1800403 (2310072) | The seller's template configuration is invalid `[M]` | Correct the template |

Targeting categories change over time. Use Targeting Search to see which targeting categories are currently available before assuming one exists `[M]`.

*How this relates to the module.* The module says an edited rejected ad is resubmitted automatically and that a second rejection cannot be sent for another review. The API message for code 2490427 states the same outcome from the other side (the rejected ad cannot be re-enabled, so make a new ad). The two are not in conflict, but a reader working through the API should expect the "create a new ad" route `[M]`.

Sources: F583–F585, F610–F622, F574–F576, F580, F581, F609, F613, F796.

#### Rate limits and retries
A **rate limit** is a cap on how many requests an app may send in a period; passing it makes the platform refuse requests until the period resets.

- *Marketing API.* Exceeding the limits returns messages saying too many requests were made in a short time `[M]`. The pages read give no number. After you hit a limit, slow down using **exponential back-off**, which means waiting longer after each failure (for example 1 second, then 2, then 4 and 8) `[M]` `[I]`. Two preventive steps: create a queue that paces your calls, and validate input before calling so that invalid-parameter errors do not waste requests `[M]`.
- *MCP servers.* Requests are limited per app and per user; exceeding the limit returns a rate-limit error `[M]` (see section 2.6).
- *Meta Business Agent Platform.* Most endpoints allow 1,000 requests per hour for each app and `entity_id` pair `[M]`. Worked example `[I]`: one app that serves three businesses (three `entity_id` values) can make up to 1,000 calls an hour for each, so 3,000 in total, but not more than 1,000 for any one business. The Agent Test API is tighter: 500 requests per hour per `entity_id` and 10,000 per hour per app `[M]`; arithmetic: 10,000 ÷ 500 = 20, so about 20 businesses testing at full speed would use up one app's allowance `[I]`. A 429 error from the quickstart test means the hourly test-message limit per phone number was exceeded `[M]`.
- *Retrying safely.* An **idempotency key** is a unique label you attach to a create request. If the request is repeated with the same key, the platform does not create a second copy, so you can retry safely after a timeout without duplicates `[M]`. The app needs `ads_management` and an access token for the ad account `[M]`. An invalid key returns error 100 (subcode 1349016) and creates no object `[M]`.

Sources: F587–F589, F623, F624, F702, F626, F625, F586, F873, F622.

#### Authorisation for ads about social issues, elections or politics
Ads about social issues, elections or politics are one of the policy areas covered in [13-policy-privacy](13-policy-privacy.md). The account-side rules are these.

1. *Who must be authorised.* Anyone who creates, edits, publishes or pauses such ads `[M]`. An advertiser who wants to run election or political ads in a country must complete the authorisation process for that country `[M]`.
2. *What the ads need.* Ads targeting a country that refer to political figures, parties or elections, including get-out-the-vote campaigns, need authorisation, "Paid for by" disclaimers and an entry in the Ad Library `[M]`.
3. *Documents.* All documentation must name the country you are authorised for, and must be current and unexpired `[M]`.
4. *Time.* Review can take up to 72 hours `[M]`. The module's figures of 24 hours (ordinary ad review) and 48 hours (requested re-review) describe other processes, so allow for the longer one when planning a launch around an election `[I]`.
5. *Which ad accounts.* In the Enable section, tick each ad account you want to use for these ads `[M]`.
6. *After a reset.* You cannot mark ads as about social issues, elections or politics until you complete the linking process again and your disclaimers are linked `[M]`.
7. *Penalty.* Advertisers who repeatedly run electoral or political ads without authorisation may face restrictions, including permanent loss of the ability to advertise `[M]`. Without the authorised user, the API returns error 2708008 (table above) `[M]`.

Instagram authorisation has its own button: Authorise, under the heading "Run ads on Instagram (optional)", and requests are typically reviewed within 72 hours `[M]`. The page read does not say whether this is the same process as political authorisation (section "What is not known").

A caution: anyone who claims they can get your business verified on Facebook for a fee is running a scam `[M]`.

Sources: F620, F631–F638, F654, F655, F726.

#### Cryptocurrency advertising
Running ads that promote trading of cryptocurrency or related products requires meeting Meta's eligibility requirements, which include licences from countries with developed cryptocurrency regulatory frameworks, and not every application is approved `[M]`.

*Applying.*
1. In the Authorisations and verifications tab, click "View details" next to "Cryptocurrency ads" `[M]`.
2. Give business details and the ad accounts to be authorised `[M]`.
3. Upload the relevant cryptocurrency licence or regulatory certification. A licence not in English needs an official notarised English translation uploaded together with the original `[M]`.
4. Acknowledge that you have read the Meta Cryptocurrency Ads Addendum `[M]`.

*Afterwards.* A newly authorised ad account should show the status "Verification successful" straight away `[M]`. Authorised advertisers can extend the authorisation to other ad accounts in the same business portfolio `[M]`. To keep authorisation you must keep an active licence or certification with the relevant regulator `[M]`.

*How ad review uses it.* Ad review checks whether an ad is within the scope of the cryptocurrency ads policy. For an in-scope ad, the ad account must be approved; if it is not, the ad violates policy `[M]`. This means the common failure is not a bad ad but an unapproved account: moving an ad into another account in the portfolio only works if that account was added to the authorisation `[I]`.

Sources: F640–F653.

#### Re-review of approved ads, and review of your own rules
An AI-assistant answer says advertisers are not notified of a re-review unless the ad is found to violate standards, in which case it is rejected and delivery stops. The module already says live ads can be re-reviewed; the notification detail is only an assistant answer, so it appears in the hypotheses table, not here `[A]`.

Sources: F656.

### 2.11 Meta Business Agent: setup and agent types
**Module section:** none yet (new section); related background in [08-leads-messaging](08-leads-messaging.md) · **What changed:** new feature

#### What Meta Business Agent is
[**Meta Business Agent**](14-glossary.md#meta-business-agent) is, in plain words, an automated assistant that answers customers' messages for a business on WhatsApp. Precisely, the pages read describe an agent that is attached to a WhatsApp Business phone number, answers from the business's own information (catalog, FAQs, website pages, written instructions) and calls the business's systems through connector tools to look up or change things such as stock, orders and bookings `[M]` `[I]`. It is billed by usage (section 2.13), and Meta's WhatsApp price list already lists "Meta Business Agent" as a message category (see [08-leads-messaging](08-leads-messaging.md)). As of December 2026 the sources describe it through a developer interface called the Meta Business Agent Platform API plus WhatsApp Manager and Billing Hub screens. How much of the setup can be done without code is not documented in the pages read (section "What is not known").

Why it sits in an advertising knowledge base: many ads on Meta start a WhatsApp conversation, and what happens after the click decides whether the ad produced a sale or a lead. Section 2.12 covers what each agent type does `[I]`.

#### What you need before you start
| Need | Detail |
|---|---|
| A system user access token | Every Platform API call needs one `[M]`; another page adds that business-integration system user (BISU) tokens also work `[M]`. A system user is a non-human account that holds tokens |
| `whatsapp_business_messaging` | Authenticates the requests; the quickstart needs only this one `[M]` |
| `whatsapp_business_management` | Needed to read agent data (evaluations, insights, connector logs). With only the messaging permission, reads return an empty result, not an error `[M]` |
| Terms of Service accepted | The business accepts the Meta Business Agent Terms of Service for the WhatsApp number, in WhatsApp Manager during setup `[M]`. Solution Partners and Tech Providers must accept them too or calls are rejected `[M]` |
| The version header | Send `X-API-Version: 2.0.0` on Meta Business Agent Platform endpoints; without it the call uses the endpoint's oldest supported version, such as 1.0.0 `[M]`. Cloud API endpoints can use another version, and Thread Control takes 1.0.0 `[M]`. Use the version shown on each endpoint's reference page `[M]` |
| A payment method (only for live use with everyone) | A credit or debit card, or an eligible credit line, attached to the Meta Business Agent account in Billing Hub `[M]` |

*Common mistake:* a token with only the messaging permission lets you set the agent up but shows empty lists afterwards, which looks like "the agent has no data". Add the management permission `[M]` `[I]`.

Sources: F662–F669, F676, F678, F680, F681, F682, F695, F703, F737.

#### Setup order
1. *Check eligibility.* Call the eligibility check for the phone number. If `is_eligible` is false, that number cannot run a Meta Business Agent `[M]`. The check does not need Terms acceptance, but onboarding and testing do `[M]`. A 403 error means the business has not accepted the Terms for that number `[M]`.
2. *Onboard the agent.* Onboarding is mandatory; until it succeeds, the other endpoints report that no agent exists `[M]`. The quickstart leaves the agent turned off, changes no live routing and reaches no WhatsApp users `[M]`.
3. *Give it knowledge.* A new agent answers from existing business information, so early replies are general `[M]`. Add FAQs, instructions and a website crawl. Website knowledge is a snapshot taken at crawl time: poll the website entry until `crawl_status` shows the crawl has finished, and re-crawl whenever pages change materially `[M]`. Product data comes from the product catalog linked to the business in Meta Commerce Manager, and your integration makes no catalog API call `[M]`.
4. *Write agent instructions.* Each POST call to `agent_config/skills` creates one agent instruction `[M]`. A title is at most 64 characters, uses only lowercase letters, numbers and dashes, and cannot start or end with a dash `[M]`. Saving an FAQ, instruction or interactive message returns HTTP 400 with type `contentRejected` when the content may violate Meta's Business AI policies `[M]`.
5. *Test* (next concept).
6. *Enable.* The agent must be onboarded and enabled, shown by `rollout.enabled` set to true, before you configure agent-type features such as booking or lead generation `[M]`. Enabling is controlled by `ai_audience`, described below.
7. *Set routing.* See "Going live".

Sources: F662–F664, F670, F674, F677, F679, F683–F685, F687–F689, F704, F707, F708, F712, F714, F718, F721, F722, F760, F821.

#### Who the agent talks to: `ai_audience`
`ai_audience` decides which customers the agent answers.

| Value | Effect | Payment method |
|---|---|---|
| `ALLOWLISTED_ONLY` | Replies only to consumers on an allow list, for testing `[M]` | Not needed `[M]`; routing readiness is still required `[M]` |
| `EVERYONE` | Replies to every consumer `[M]` | Required `[M]` |

The default is EVERYONE, so an agent enabled without changing that setting replies to every consumer regardless of the allow list `[M]`. If you want a limited trial, set the allow list value explicitly before enabling `[I]`. A test that should trigger the allow-list capacity error is to add a 21st consumer phone number to one WhatsApp Business phone number `[M]`; this implies a limit of 20 numbers per business phone number, which no page read states directly `[I]`.

Sources: F670, F700, F738, F741, F806, F699.

#### Testing before going live
- *Agent Test API.* Sends a test message and returns the agent's reply. It works before the agent is turned on, is not billed, and messages sent through it never reach WhatsApp users `[M]`. `user_msg` is a required string holding the test text `[M]`. To continue a conversation, pass the `conversation_id` from the previous response; omit it to start a new one `[M]`. The conversation turns insight accepts that ID, so test conversations can be inspected like real ones `[M]`.
- *Evaluation runs.* After submitting an eval run (a batch of scenarios), poll the job status with GET until it reaches COMPLETED or FAILED `[M]`. Single-turn and scenario-suite steps need no billing, no webhook subscription and no enabled agent `[M]`.
- *What a pass does not prove.* A working reply in Agent Test does not prove that live WhatsApp routing, audience or thread ownership is set up `[M]`; calling Onboarding or Agent Test does not change live routing `[M]`. Agent Test also does not check WhatsApp delivery, formatting or timing, so test those live `[M]`.
- *Test the awkward cases.* Include an out-of-stock variant in sales scenarios `[M]`, test a booking or order reference that does not belong to the messaging number `[M]`, and load-test the booking lookup at several times normal volume while deciding in advance what the agent says if the connector is down `[M]`. An agent comparing a delivery date with a policy will occasionally get it wrong and tends to err generously, so give such checks to a tool, not to the agent's judgement `[M]` `[I]`.

Sources: F627, F629, F673, F685, F686, F690, F691, F696, F697, F698, F701, F713, F719, F720, F723, F724, F740, F774.

#### Going live: routing and thread control
A WhatsApp business number can have several apps that handle conversations. **Entry-point routing** decides which one handles a new or idle conversation from a given entry point (for example an ad's click-to-WhatsApp button) `[I]`. When Meta Business Agent is enabled and set as primary for an entry point, it handles new or idle conversations from that entry point `[M]`.

- If enabling returns "Conversation routing setup required", the owning business must follow the routing setup steps: select Business Agent as primary in the applicable routing group and save. Repeating the enablement request does not replace the existing configuration `[M]`.
- **Thread control** is how conversations are handed between the agent and a human or other app. Taking thread control is a single POST request with an action field, and needs `whatsapp_business_messaging` `[M]`. Handover events such as `control_taken` and `control_passed` are not paired notifications and are not sent to every app subscribed to the Messaging account `[M]`.
- After a *release*, the thread becomes idle and the next inbound message follows entry-point routing; the agent replies only if it is the primary for that entry point `[M]`. A successful release response confirms only that the thread is idle, not that Meta Business Agent has taken it `[M]`.

Sources: F671, F672, F674, F675, F705, F706, F752, F768, F875.

#### The entity ID
Many calls need an `entity_id`, and the pages differ on what it is. One page says it is the Business Manager ID that owns the agent, not the WhatsApp Business Phone Number ID, for the budget endpoint `[M]`. Another says the phone number ID is the `entity_id` on every endpoint in its guide except Agent Budget `[M]`. A third describes `entity_id` for usage insights as the business agent's billable account ID, an integer of at least 1, shown in Billing Hub under Accounts, then Meta Business Agent accounts `[M]`. Do not assume one value fits all: read the parameter description on each endpoint page. The phone number ID itself is in WhatsApp Manager under Account tools, then Phone numbers, in the number's details `[M]`.

Sources: F692–F694, F816, F602–F604.

### 2.12 Business Agent roles: sales, support and leads
**Module section:** none yet (new section) · **What changed:** new feature

The setup guides describe four example agents: a single-item sales agent, a booking and reservation agent (the example is car rental), a support agent (two examples: general customer support and post-purchase support) and a lead generation agent. They are sample integrations, not a closed list of agent types; the pages read do not say whether other types exist `[I]`.

#### What all agent types share
- *Connector tools.* A **connector** is, in plain words, a web service run by the business (or its software provider) that the agent calls to read or change real data. A **tool** is one named call on that connector, such as "check stock". A lead generation connector needs a publicly accessible HTTPS endpoint (an address reachable over the secure web protocol) for your CRM or lead system `[M]`.
- *Instructions say when, tools do the work.* The sample sales instruction forbids stating stock or prices that did not come from a tool call `[M]`. The agent can answer from the catalog, FAQs and website crawl, but it cannot confirm stock or sell without the connector `[M]`.
- *Scope every lookup to the messaging phone number.* The customer's WhatsApp number identifies them. The agent fills it in at runtime through a binding to the `WHATSAPP_PHONE_NUMBER` macro, so it does not ask for it and must never infer it `[M]`. Your backend must then reject any reference (booking, order, lead, refund) that does not belong to that number `[M]`. This rule is repeated for bookings, orders, leads and refunds, and each guide tells you to test it with a reference that belongs to someone else `[M]`. Reason: without it, a customer could read another person's data by typing a reference `[I]`. A `user_auth_required` flag controls whether a stored per-customer credential is injected into a connector tool call `[M]`.
- *Handoff needs a person.* An instruction to hand off to a human does nothing unless it is paired with a real staffed destination; otherwise customers are left waiting after the agent's acknowledgement `[M]`.
- *Check what happened.* Connector logs show individual error entries by default, or aggregated failure patterns when `summary_only` is true, and `include_stats=true` adds success rate and latency `[M]`. Queries default to the last 24 hours and cannot look back more than 7 days `[M]`. Reading them needs `whatsapp_business_management` as well as the messaging permission `[M]`.
- *Insights stand in for conversion.* Until client-facing booking metrics are released, agent insights are the closest available proxy for booking conversion `[M]`.

Sources: F709, F710, F716, F743, F745, F755, F762, F763, F765, F766, F767, F770, F771, F774, F780, F781, F783, F784, F820, F819, F630, F759.

#### Sales: the single-item purchase agent
*What it does:* sells one item at a time in the chat. It needs at least one agent instruction and a connector with `check_stock` and `create_order` tools `[M]`; a working flow has three tools in all: check stock and price, place the order, and check an existing order `[M]`.

- `check_stock` must be called before the agent says an item is available or quotes any price `[M]`.
- *Catalog shape matters.* Each sellable variant should be its own catalog item, because the agent orders variants and cannot reliably match sizes written inside a description `[M]`. Group variants under a shared item group so the agent can offer another size or colour when the requested one is out of stock `[M]`.
- *Defaults.* Quantity defaults to one unit. `delivery_speed` is standard or express, and defaults to standard when the shopper does not choose `[M]`.
- *Payment is not taken.* The flow creates an order and does not capture payment; payment goes through your checkout or an invoice `[M]`.
- *Limits.* The sales agent has no tools for refunds, replacements or lost parcels and should move those cases on to a person `[M]`. `check_order_status` must fail when the order number does not belong to the shopper's phone number `[M]`.

Worked example `[I]`: a shopper writes "black trainers, size 42". The agent calls `check_stock` for that variant; the connector returns "in stock, EUR 79"; only then does the agent quote EUR 79 and offer an order with quantity 1 and standard delivery. If the size 42 variant is out of stock, the shared item group lets it offer size 43 or another colour.

Sources: F775–F786, F776, F777, F820, F822, F823.

#### Booking and reservation (car-rental example)
*What it does:* searches availability, creates, checks, changes and cancels reservations `[M]`. It needs five connector tools: `search_vehicles` (with latitude and longitude), `create_reservation`, `check_reservation_status`, `modify_reservation` and `cancel_reservation` `[M]`.

- *Create.* `create_reservation` holds the vehicle but does not take payment `[M]`. Its description tells the agent to confirm class, location and both dates before booking `[M]`. When candidate branches are only a few miles apart, the agent should ask the renter to choose rather than pick the closest `[M]`.
- *Look up.* When a renter asks about a booking, the agent must ask for the booking reference first if none was given; the reference is passed exactly as given, for example NF-482913 `[M]`. The lookup must fail when the reference does not belong to the renter's WhatsApp number, which the `renter_phone` parameter lets the backend check `[M]`.
- *Modify.* `modify_reservation` may be called only after `check_reservation_status` confirms the booking is changeable and the renter accepts the new dates and rate difference. It changes dates only and has no field for add-ons, so an add-on needs its own write tool `[M]`. If the rate is non-changeable, the agent must quote the policy instead `[M]`.
- *Cancel.* `cancel_reservation` may be called only after the status check confirms the booking is cancellable and the renter has confirmed. It must never be called for damage, billing disputes or accidents; those renters are sent to the support team `[M]`.
- *Identity and reminders.* The agent does not collect ID in the rental flow; identity is checked at pickup `[M]`. Reminders are sent as marketing or utility messages outside the agent thread, within WhatsApp's 24-hour messaging window rules `[M]`.
- *Catalog.* Vehicle data comes from the linked product catalog, and class variants should share an item group so the agent can offer an alternative when one is booked out `[M]`.

Sources: F742, F744, F746–F751, F753–F758, F818, F628, F708.

#### Support: customer support and post-purchase support
*What it does:* answers policy questions and starts actions such as returns, with refunds and ticket questions in the post-purchase example `[I]`.

- The `start_return` tool should be called only after confirming the item and reason, and only when the item is within the returns window `[M]`.
- The refund status lookup must be scoped to the messaging phone number, as the booking lookup is `[M]`.
- If the agent needs a second call to learn a ticket's fare conditions, it may answer from general policy instead; decide in advance whether that is acceptable `[M]` `[I]`.
- The same guidance applies to date comparisons: the agent may err generously, so compute returns-window decisions in the tool `[M]` `[I]`.

Sources: F761, F771, F773, F629.

#### Leads: the lead generation agent
*What it does:* collects a customer's request for a service and submits it to the business's lead system, with a handoff to staff `[I]`. Setup needs the publicly accessible HTTPS endpoint and a staffed destination for handed-off conversations `[M]`. The flow needs three connector tools: a delivery-coverage check, a lead submission and a lead status check `[M]`. `contact_phone` is bound to the `WHATSAPP_PHONE_NUMBER` macro so the platform fills it at runtime, and the agent should never ask for or infer it `[M]`. The lead status check must fail when the lead reference does not belong to the customer's number `[M]`. Packages are read from the Meta product catalog in Commerce Manager, not through the agent API `[M]`. Taking thread control is a single POST with an action field `[M]`. Connection to ad-side lead data (instant forms, the Conversion Leads app) is in section 2.14 and in [08-leads-messaging](08-leads-messaging.md).

Sources: F714–F716, F715, F762–F766, F768, F770.

### 2.13 Business Agent cost, usage and troubleshooting
**Module section:** none yet (new section); billing background in [00 — Foundations, section 2.9](00-foundations.md) · **What changed:** new feature (cost controls) and new feature (product-default preview)

#### Cost: billing and the agent budget
Billing for Meta Business Agent needs a credit or debit card, or an eligible credit line, attached to the Meta Business Agent account in Billing Hub `[M]`. The rate per message is in [08-leads-messaging](08-leads-messaging.md). A separate control caps usage.

An [**agent budget**](14-glossary.md#agent-budget) is, in plain words, a ceiling on how much the agent may be used. It is not money spent on ads and it is not an Ads Manager budget. Precisely, it is a limit in tokens or in AI turns over a time window, set through the Agent Budget endpoint `[M]`. A **token** is a small chunk of text the AI reads or writes, the unit in which language-model use is usually counted `[I]`; an **AI turn** is one reply cycle of the agent `[I]`.

| Field or rule | What it means |
|---|---|
| `unit_type` | Must be `token` or `ai_turn` `[M]` |
| `max_budget` | A positive whole number in the budget's unit, within the time window `[M]` |
| Start and end dates | Outside them the budget does not apply, so a finished campaign (the page's word for a budgeted period) stops capping usage `[M]`. Usage from before the start date is ignored `[M]` |
| Token budget scope | Caps usage across the whole Business Manager `[M]` |
| AI-turn budget scope | Applies to each conversation `[M]` |
| No budget configured | Unlimited usage `[M]` |
| When the cap is reached | The agent finishes its current turn, stops replying to new messages and hands the conversation to a human until the window resets `[M]` |

Worked example `[I]`: a token budget with `max_budget` of 2,000,000 over a month. Once the month's usage reaches 2,000,000 tokens, the agent finishes the reply in progress and then stops, and each new message goes to a person until the window resets. An AI-turn budget of 20 does something different: it stops one long conversation after 20 agent replies and hands that conversation over, while other conversations continue.

*Common mistake:* leaving the budget unset because nothing seems to need it. The default is unlimited, and the default audience is everyone (section 2.11), so a new agent can spend without a ceiling `[M]` `[I]`. Also confirm that a human really receives the handoff (section 2.12).

The Agent Budget endpoint takes the Business Manager ID as `entity_id`, unlike most other endpoints (section 2.11) `[M]`.

Sources: F669, F692, F807–F813, F817, F810, F816.

#### Usage insights
The usage insights endpoint reports consumption by time bucket. The `dimensions` field accepts `channel` and/or `sender_id`; omit it to total the whole agent per bucket `[M]`. If `metric_types` is not passed, each row includes `billable_messages`, `billable_tokens` and `cost` `[M]`. `entity_id` here is described as the billable account ID, found in Billing Hub (section 2.11) `[M]`. Use it to compare token cost with conversations to decide whether a budget fits `[I]`.

Sources: F693, F694, F814, F815.

#### Common problems
| Symptom | Likely cause | Fix |
|---|---|---|
| Reads return an empty result | Token lacks `whatsapp_business_management` `[M]` | Add the permission |
| 403 on onboarding or test | Terms of Service not accepted for that number `[M]` | Accept them in WhatsApp Manager |
| Calls behave like an old version | `X-API-Version` header missing, so the oldest supported version is used `[M]` | Send 2.0.0 |
| 400 `contentRejected` when saving | Content may violate Meta's Business AI policies `[M]` | Rewrite the FAQ, instruction or message |
| "Conversation routing setup required" | Business Agent not primary in the routing group `[M]` | Select it as primary and save; repeating the request does nothing `[M]` |
| Agent replies to strangers during a trial | `ai_audience` left at the default EVERYONE `[M]` | Set the allow list value first |
| Agent stops answering mid-month | Agent budget reached `[M]` | Raise the budget, or wait for the window to reset |
| Answers use old website content | Website knowledge is a snapshot `[M]` | Re-crawl |
| 429 on tests | Hourly test-message limit per phone number exceeded `[M]` | Wait for the hour to pass |
| Agent cannot sell or confirm stock | No connector; catalog, FAQs and crawl only improve replies `[M]` | Build the connector tools (section 2.12) |

Sources: F625, F663, F665, F668, F674, F675, F704, F705, F712, F806, F809, F820, F688.

#### Previewing which products an ad will show by default
When an ad shows catalog products, Meta can pick a **product set** (a saved group of catalog products, see [07-catalog-commerce](07-catalog-commerce.md)) as the default. A read-only preview endpoint, "catalog suggestions", lets you see which set would be marked as the default for a given objective before you create the ad.

- *Requests.* Send the preview to the `ads-api.facebook.com` host, not `graph.facebook.com` `[M]`. The `objective` parameter is required and must be OUTCOME_SALES, OUTCOME_TRAFFIC, OUTCOME_ENGAGEMENT or OUTCOME_LEADS; any other value returns HTTP 400, code 100 `[M]`. The objective can change which set is marked default `[M]`.
- *Versions.* The preview is available from API version v26.0; the product-extensions default applies only to ads created with v27.0 or later `[M]`. The pages read do not define "product extensions" beyond this.
- *Reading the result.* At most one set is marked `DEFAULT_ON`, meaning Meta may use it for the default `[M]`. Sets marked `NEEDS_CONFIRMATION` are not used by Meta for the default and are used only if the advertiser selects them `[M]`. `strategy_type` says how Meta selected a set, for information only `[M]`. Meta never selects the catalog's "All Products" set as the default `[M]`. The preview returns no sample products `[M]`.
- *Limits of the preview.* It is read-only: it does not turn on product extensions or change catalogs, product sets, creatives or ads `[M]`. It does not check every condition for the default, so the default applied when the ad is created can differ from the preview `[M]`. To accept the default, create the creative without setting `product_extensions`; Meta decides when it processes the ad `[M]`.

Decision it drives: check the preview before launch, and after launch look at which products actually showed, not at which the preview predicted `[I]`.

Sources: F734, F735, F794–F802, F871.

#### Catalog feed fields that came up
Three category fields accept only fixed values: `app_category` accepts Games, Productivity, Social, Entertainment, Education, Utilities, Lifestyle, Health & Fitness, Business or Other; `media_category` accepts Movie, Music, TV Show or Other; and `google_product_category` must be a category from the latest downloadable list in the Business Help Center `[M]`. A feed's schedule minute must be 0 to 59 and defaults to 0, or to the current minute for hourly intervals `[M]`. See section 2.14 for the rest of the catalog rules.

Sources: F789–F792.

### 2.14 CRM and commerce integrations at account level
**Module section:** none yet (new section); related: [00 — Foundations, section 2.3](00-foundations.md) (assets) · **What changed:** new feature

This section covers the connections between an ad account and the business's other systems: a customer database, a commerce platform, product feeds. The deeper treatment is in [02-signals](02-signals.md), [07-catalog-commerce](07-catalog-commerce.md) and [08-leads-messaging](08-leads-messaging.md).

#### The Conversion Leads app for Salesforce
The [**Conversion Leads app**](14-glossary.md#conversion-leads-app) is, in plain words, a free add-on installed inside Salesforce (a customer relationship management, or CRM, system) that tells Meta what happened to each lead after the form was filled in, so the ad system can learn which leads become customers. This guide describes version 1.2.2 `[M]`. It needs Salesforce Sales Cloud with Lightning Experience, and a System Administrator to install it; the app is free `[M]`.

*How it works.* The app is connected once per Salesforce org (one Salesforce installation), which authorises it to send events to your Meta dataset (the container for event data, see [02-signals](02-signals.md)) `[M]`. The connection belongs to the org, and all users' events use the same connection `[M]`. For standard users, the app stores each event in a queue inside Salesforce instead of sending it immediately `[M]`. Before sending, it hashes certain customer fields with SHA-256 (a one-way scramble, so Meta receives a code, not the readable value) inside Salesforce `[M]`; the pages read do not list which fields. Only Leads and Opportunities created or updated after the app is configured send events; historical data is not sent `[M]`. The event time comes from the mapped field, which defaults to SystemModstamp `[M]`.

*Who needs what.*

| Person | Needs | Effect if missing |
|---|---|---|
| The person who connects (one time) | Both a Meta business portfolio admin for the dataset and a Salesforce admin `[M]` | Connection cannot be completed |
| The installer | Receives the Meta Conversion Leads Admin permission set automatically `[M]` | |
| Admin permission set | Everything in User, plus Manage Named Credentials and the app's authentication settings `[M]` | |
| User permission set | Cannot click Connect or Reconnect; the button is disabled `[M]` | |
| Every user who edits Leads or Opportunities | The User permission set plus Read access to every mapped field `[M]` | Nothing is sent and no error is shown `[M]` |
| Integration or automation users that create or update Leads | The same User set and field access `[M]` | Same |

*Silent failure is the main risk.* A Salesforce user with neither permission set produces no events and sees no error, and field-level permission failures produce no error on the record, so the edit silently sends nothing `[M]`. Check coverage by comparing counts in Diagnostics against Salesforce, remembering that Diagnostics does not count events still waiting in the Salesforce queue `[M]` `[I]`.

*Lead identity.* The Lead ID input, which stores the Meta-generated lead ID, is the most important customer field to map `[M]`. Salesforce Lead Capture includes an External Lead ID field, which the app selects by default `[M]`. Lead Capture itself is optional; the lead only needs the Meta Lead ID, however it arrives `[M]`. A lead counts as delivered when the Lead Capture row for app ID 189098191448990 shows Success `[M]`. On a Page with default leads access, connected CRMs such as Salesforce Lead Capture get access automatically; if the Page uses customised leads access without Salesforce Lead Capture, leads stop reaching Salesforce until you assign the CRM `[M]`. Test leads cannot be created from Facebook accounts using the ad-free subscription, because a test lead counts as an ad `[M]`.

Sources: F729, F730, F793, F841–F862.

#### Other CRMs through Zapier
With Zapier, the CRM is the trigger app and "Facebook Conversions" with the "Send Funnel Event" action is the action app `[M]`. To connect from the Zapier side, turn on the permission under Datasource, Setting, Conversions API, Choose a partner, Zapier `[M]`. Send every sales-process stage as it is updated, including the initial raw lead stage `[M]`. A lead that reaches the Customer stage should have its three earlier stages sent as they occurred `[M]`. Reason: the model learns from the path, not only the end `[I]`.

Sources: F731, F732, F863, F864.

#### Ad-account webhooks
A **webhook** is a message Meta sends to your server when something changes. The notification only signals the change; you must then poll (request) the Marketing API to read the details `[M]`.

1. Connect an app to an ad account by calling the account's `subscribed_apps` edge with an admin access token for that account; the app needs `ads_management` `[M]`.
2. The ad account inherits the fields registered in the subscription step, so the call takes no `fields` parameter `[M]`.
3. When an ad account is closed or disabled, Meta removes the app connections made this way `[M]`. Reactivation does not restore them: repeat the `subscribed_apps` POST with an admin token that has `ads_management` to receive events again `[M]`.

Common mistake: a webhook feed that stops after an account was disabled and reactivated, which looks like a Meta outage `[I]`.

Sources: F572, F733, F865–F870.

#### Commerce platform integration
A commerce platform partner (software that runs online shops for sellers) connects each seller to Meta's Commerce Manager.

1. *Start with a test account.* A test commerce account lets you create a Facebook shop visible only to your team, place test orders and manage them through the API, without the setup a real account needs `[M]`. Test the buyer experience end to end before publishing the Shops `[M]`.
2. *Onboard a seller.* A new partner can be onboarded manually or through a Commerce Manager redirect with OBO (the pages read do not expand this abbreviation) `[M]`. The redirect must include `redirect_url` and your `app_id`; Commerce Manager then returns the new CommerceMerchantSettings ID as `cms_id` `[M]`. Platform partners must authenticate each seller's Commerce Merchant Settings before performing order management `[M]`. To be listed on Meta's Business Apps, the partner must provide a custom authentication page on its site `[M]`.
3. *Monitor.* The commerce webhook is the way to monitor commerce account status changes `[M]`.
4. *Validate.* The test Commerce Merchant Settings account must belong to a different business manager than the platform business manager that holds the order management app `[M]`. With the test account linked, new orders should show "Pending acknowledgment", not "Pending" `[M]`. Feed API calls must succeed and the error or diagnostic report must be pulled through its endpoint `[M]`. After the refund call, the order must show as refunded and the money must be returned to the customer account `[M]`. Also follow the seller test checklist with a test account and the first onboarded seller `[M]`.

Sources: F569, F658, F659, F660, F661, F832–F840.

#### Catalog item rules in the API
These API rules apply to feeds and item types beyond ordinary products.

- *Feeds.* In an `update_only` upload, each existing item needs only its `id` plus the fields being changed `[M]`. Every item in a supplementary feed needs an `id` that matches an existing product in the attached primary data source `[M]`. The Product Feed Activities edge does not support creating items; create feeds on the Product Feed node `[M]`.
- *Content IDs.* Each content ID must be unique within the catalog. For Advantage+ catalog ads, it must exactly match the content ID in the Meta Pixel code, and it can be at most 100 characters. This is stated for activities, apps and software and professional services alike `[M]`.
- *Activities* (tours, concerts and similar). Need the `catalog_management` permission `[M]`. `activity_category` accepts only Comedy, Concert, Conference, Sports, Theater, Tour, Transfer or Other `[M]`. The description is plain text, not all capitals, at most 9,999 characters `[M]`. `activity_date` is for one-off activities only, formatted YYYY-MM-DD `[M]`. The Product Catalog Activities edge does not support updates; use the Activities node `[M]`.
- *Apps and software, and professional services.* Both need `catalog_management` `[M]`. Update with a PUT request to the item's node and delete with a DELETE request `[M]`. The app or software name is shown in ads and is limited to 200 characters `[M]`.
- *Video upload through the API* works only for ad accounts, not business accounts, and the app user must be able to perform the CREATE_CONTENT task on the ad account `[M]`.

Sources: F560–F568, F607, F608, F727, F728, F736, F826–F831, F872.

#### Account-level controls that also matter
Content type exclusions can be applied at the ad account level in the Meta Brand Safety and Suitability Centre, and additional publisher block lists can also be applied at that level `[M]`. People in the ad account can change the filter for an ad set, but only to a more restrictive setting `[M]`. Available payment methods depend on the ad account's country, currency and payment setting, and the payment method chosen when you create your first ad sets the account's payment setting `[M]` (see section 2.9 of the module).

Sources: F876–F880.

### 2.3 The assets and how they relate: additional facts
**Module section:** [00 — Foundations, section 2.3](00-foundations.md) · **What changed:** new limits and procedures (people, partners, two-factor authentication)

The published module explains the portfolio, the ad account roles and the partner-sharing restriction. The pages read since then add numbers, procedures and one security rule that the module lacks.

#### Limits on ad accounts and people
A business starts with an **ad account creation limit** of one. Meta's help pages say a business keeps that limit until it has made a confirmed payment, and that after the first successful payment Meta may allow more ad accounts `[M]`. Signing up for Facebook gives a person one ad account by default, and a valid payment method must be set up before that person can advertise `[M]`. Two ceilings apply once accounts exist: one person can manage up to 25 ad accounts, and one ad account can be assigned to up to 25 people `[M]`. A closed ad account still counts towards the ad account limit `[M]`. What this means in practice `[I]`: closing an account does not free a slot, so an agency that opens and closes accounts per client should count the closed ones when it plans how many it can hold.

#### Two ways to give access: assign assets or assign people
Business settings offer the same permission from two directions. In *Assign assets* you pick a person first and then give them one or more assets; in *Assign people* you pick an asset first and then give people access to it `[M]`. Both start under **People** in the Settings menu `[M]`. Removing someone: open People, click the person's name, click Remove and confirm; in business settings the same removal is done by hovering over the name, clicking Remove and then Confirm `[M]`. Anyone can remove themselves from an ad account without being an admin `[M]`. There is no "edit role" button on the page described: to change someone's role, remove them and add them again with the new role, then click Confirm `[M]`. Permission changes on an ad account take effect immediately, and opening Ad account settings may ask you to re-enter your password `[M]`. If a partner's own permission settings limit what you hold, you may be unable to give another person full access to that asset `[M]`.

#### Partners: sharing assets, asking for assets, and the one thing a partner cannot do
A **partner** is another business portfolio (for example an agency) that you share assets with or that shares assets with you. The page is **Partners**, listed under the Users section of the Settings menu `[M]`. There are two directions.

| You want to | Steps (as the help pages describe them) |
|---|---|
| Give a partner access to your assets | Settings, Users, Partners, click Add, choose "Give a partner access to your assets" `[M]` |
| Ask a partner to give you their assets | Settings, Users, Partners, click Add, choose "Ask a partner to assign you their assets"; choose the role your business has and the role the partner has, then Next; review and click Send request; you are notified when the partner acts; you can cancel the request from the Partners tab `[M]` |

You can also request access to assets held in your partners' portfolios `[M]`. One rule matters for agencies: a partner that has full control of an asset still cannot share that asset with a different business; only the organisation that owns the asset can `[M]`. Why this matters `[I]`: if an agency creates the ad account and a second agency is hired later, the second agency must receive access from the owner, not from the first agency.

#### Two-factor authentication for a business portfolio
**Two-factor authentication** is a login check that needs a second proof (a code) in addition to the password. The module mentions only that not meeting its requirements can cause a restriction. The rules are:

- Meta recommends keeping it on `[M]`.
- For a business portfolio less than 90 days old it is optional: the person with full control chooses between admins only, everyone, or off `[M]`.
- For some portfolios more than 90 days old, Meta requires it automatically for security reasons; when Meta has done that, the full-control person cannot turn the requirement off `[M]`.
- To change it: open Settings in Meta Business Suite, then use the drop-down next to Two-factor authentication to choose who it applies to; the "No one" option turns the requirement off; the change takes effect as soon as you confirm `[M]`.
- If you browse in private mode or clear history when the browser closes, Meta cannot recognise your device, so you may be asked for a code at every login even on the same computer; if you are asked for a code and have none, you can generate one from your phone `[M]`.

#### Other account-security pages
Business verification can be completed only from the Business info section of settings `[M]`. Meta provides a way to report a suspicious permission request and a form to report an unwanted person who controls one of your Facebook Pages `[M]`. Before troubleshooting Instagram ads, the Instagram profile must be connected to a Facebook profile; to change which Facebook profile it is connected to, the Instagram app path is Menu, then Meta account and Manage account, then Manage on the connected profile, then "Move out of this Meta Account" `[M]`.

Sources: F1488–F1491, F1677–F1680, F1552–F1554, F1610, F1646–F1647, F1652–F1653, F1664–F1665, F1574–F1578, F1682–F1687, F1735, F1589, F1614–F1623, F1708–F1710, F1649–F1651

### 2.6 A tour of Ads Manager: additional facts
**Module section:** [00 — Foundations, section 2.6](00-foundations.md) · **What changed:** new features and procedures (rules, combining ad sets, activity history, reports)

The module's tour did not open Reports, Export or Grouping and names Automated rules only as a menu entry. The pages below fill those gaps.

#### Switching ad accounts and setting a schedule
The business asset drop-down is at the top left of Meta Ads Manager; choosing another ad account shows that account's campaigns, ad sets and ads in the table, and "View more" lists accounts that are not shown at first `[M]`. To set or edit a campaign schedule, open the Schedule or the "Budget and schedule" section (the name depends on the app version) `[M]`. If Schedule is missing you may lack permission to edit the campaign, and a person with full access to the ad account must grant it `[M]`. With a daily budget and no end date the ad keeps running until you stop it `[M]`. In the mobile app, schedule changes are saved with Publish `[M]`. Facebook ads start once approved on the chosen start date and stop at 23:59 on the chosen end date `[M]`.

#### Opportunity score
The **opportunity score** is shown on a 0 to 100 point scale and represents how well optimised your campaigns, ad sets and ads are; it sits above the campaigns table on the Campaigns tab, and an Actions column can show recommendations that may raise it if applied `[M]`. Developers can also read a history: see the performance-recommendations section below.

#### Activity history: who changed what
Open the activity history to see changes made in the account. Anyone with the admin or advertiser role can change an ad account's campaigns `[M]`. The filters are:

| Filter | What it shows |
|---|---|
| Account activity | When ads were approved or rejected and when the ad account changed `[M]` |
| Budget activity | Budget changes, and changes to the payment method such as removing an expired card `[M]` |
| Run status | An ad being paused, resumed or deleted `[M]` |
| Activity types | All activity on the ads, or only budget, schedule, targeting and other updates `[M]` |
| Changed by | Your own changes under your name; changes made by an automated rule under the rule's name `[M]` |

To learn how an ad was created, search "Ad created" in the side panel; the hover text "Using: Power Editor" means the ad was created from Ads Manager `[M]`. The practical use `[I]`: when delivery changes overnight, filter Changed by for a rule name before blaming the auction.

#### Automated rules
An **automated rule** is a saved instruction that checks conditions on a schedule and then does something, such as turning off an ad set. The steps from the help pages:

1. Select a campaign, ad set or ad in the campaigns table; open More and choose "Create a new rule" `[M]`.
2. Choose the rule type: *Custom rule* (you pick the conditions in a form), *Reduce auction overlap* (stops your ad sets competing against each other) or *Reduce audience fragmentation* (combines ad set audiences so budgets are spent more efficiently) `[M]`.
3. Use the Action drop-down to set what the rule does when its conditions are met; add conditions, and more with the + button `[M]`.
4. Set the time range (how many days of data the rule reads) and the schedule (how often it is checked) `[M]`.
5. Select Create; this makes the rule active `[M]`.

*Editing.* Open Automated rules in Ads Manager and select the rule name. You can change the condition, the time range, the attribution window, the notification settings and add subscribers, then select Save rule `[M]`. You cannot change where the rule applies or which actions it takes; for that, delete the rule and create a new one `[M]`.

*Checking and switching.* After opening Automated rules, the Manage rules table lists rules; a blue toggle means a rule is on and a grey toggle means off `[M]`. Results appear under Activity on the left `[M]`. Ad sets can also turn off on their own when they spend their budget, pass an end date or under-deliver, so check for those causes before crediting a rule `[M]`.

A practitioner's example of a rule is in the evidence table below.

#### Combining ad sets when audiences are fragmented
**Audience fragmentation** is Meta's name for several ad sets that reach overlapping people, so each one gets less data and spends less efficiently. When Meta detects it, Meta recommends combining the ad sets, which can help budget spend more efficiently and exit the learning phase sooner `[M]`. A rule can do this automatically, and you get a notification when it happens `[M]`. What happens to the pieces:

| Part | Result of combining |
|---|---|
| Which ad set is kept | The one with the best cost per result and cost per action `[M]` |
| Audiences | Added together; the combined audience can end up wider than the sum of the originals `[M]` |
| Budgets | All the budget moves to the kept ad set; daily and lifetime budgets can be combined; if the kept ad set uses a lifetime budget, the whole combined budget is delivered as lifetime `[M]` |
| Creative | Duplicate ad creative is deleted `[M]` |

Why check before turning this on `[I]`: a wider combined audience and a moved budget change what the surviving ad set is optimising for, so treat it as an edit to the campaign and watch its learning status afterwards.

#### Scheduled reports and delivery reports
Recurring email schedules work only for single-account reports; cross-account reports cannot be scheduled `[M]`. Scheduling needs administrator, advertiser or analyst access to the ad account `[M]`. Ads Reporting opens from the main menu under Analyse and report, or from the Export drop-down with "Create custom report" `[M]`. Depending on the version, the schedule email is turned on from a link under the report name (add the subscriber, apply) or from the cog icon in report settings (toggle on, apply); then click Save `[M]`. To share a report with someone who has no ad account permission, export it and send the file `[M]`.

A downloadable **delivery report** is available for some features; Meta says some of these features are being introduced gradually and may not yet be visible `[M]`. Impressions in it are approximate and can differ slightly from Ads Manager `[M]`. The data lags by about three to five days, the second line of the spreadsheet shows the dates covered, and downloading weekly lets you collect a longer range than 30 days `[M]`.

#### Brand safety controls
Meta says brand suitability controls are designed to help place ads next to content and publishers that suit the brand; live videos can also be excluded for a single campaign in Ads Manager `[M]`. Publisher block lists have limits on entries; business-level lists apply to the whole organisation, and campaign-level lists are not designed for regular use `[M]`. The inventory filter passes from the ad account down to campaigns and ad sets: an account set to Limited can use only the Limited filter, and an account set to Moderate can use Limited or Moderate `[M]`. Meta does not publish the entry limit in the page read (see "What is not known").

Sources: F1544–F1551, F1564–F1565, F1584–F1588, F1624–F1632, F1724–F1734, F1567–F1573, F1604–F1609, F1666–F1676, F1711–F1718, F1701–F1707, F1503–F1504, F1528–F1530, F1611–F1613

### 2.9 Budgets and billing basics: additional facts
**Module section:** [00 — Foundations, section 2.9](00-foundations.md) · **What changed:** new rules (payment mode lock-in, currency change, receipts)

The module lists the billing modes. It does not say how the first payment method decides the mode, nor how to change currency, so those follow.

#### The first payment method may fix the billing mode
Paying first by PayPal, or by a card whose bank supports recurring card payments, sets the account to **automatic payments**; other starting methods, including local manual methods, set it to **available funds**, where you add money before ads run `[M]`. The first choice may lock the account into one mode `[M]`. Choosing a local manual method sets available funds `[M]`. Which methods you can use depends on the country and currency of the ad account, and some are reachable only on desktop or only on mobile `[M]`. Accepted cards are American Express, Discover, Mastercard, Visa and JCB; bank account payment is by direct debit in supported countries only; local manual methods such as Boleto Bancario, Alipay, VNPay and UPI exist only in supported countries and currencies `[M]`.

#### Available funds, in detail
With available funds the account holds an available balance, which you fill manually or automatically before ads run `[M]`. Spend is deducted from it up to once a day `[M]`. There is no payment threshold `[M]`. **Auto reload** adds funds when the balance falls below an amount you choose, so ads are not interrupted `[M]`. Add enough that ads do not stop earlier than you intend `[M]`. Available funds are used first for payments; with none left, the default payment method is charged `[M]`. Local payment methods can only add money to available funds and cannot currently be saved to the account `[M]`. In some countries stablecoin USDC may be offered for adding funds `[M]`. If an account is on available funds, the add-a-payment-method steps below do not apply: add money with a manual payment method instead `[M]`.

#### Adding a payment method
Requirements: a method Meta accepts, enabled for online transactions, connected to the phone that receives any one-time password, with the phone to hand `[M]`. Steps: Billing and payments, then Payment settings in the left menu, select the method, Next, and follow the screen `[M]`. If several methods are saved, choose a default `[M]`. The method used to buy an ad is saved to the ad account `[M]`. Only an ad account admin can add or edit payment methods; an advertiser who is not an admin cannot, and a payment method must exist before ads can be shared `[M]`. For an unrecognised charge, ask everyone who shares the account or method, since they may have run ads `[M]`.

**PayPal.** The currency must be one PayPal accepts, and pop-ups must be enabled in the browser `[M]`. Add it from Payment settings in Ads Manager with Add payment method `[M]`. Meta pays PayPal's transaction fee, so there is no extra charge for that; a foreign exchange fee may apply if the PayPal currency differs from the ad account currency `[M]`.

#### What you are charged for
The charge choices depend on the campaign objective, and some objectives allow charging only for impressions `[M]`. A new ad account has to spend at least USD 10 on impression charging before it can switch to other choices `[M]`.

#### Changing currency and time zone
Currency can be changed once every 60 days, and only when there is no current balance; you must be an admin of the ad account `[M]`. Steps: Payment settings in Ads Manager, Edit in Business info, choose the new currency and time zone, Save `[M]`. Consequences, which are the reason to read before clicking:

1. This creates a new ad account `[M]`.
2. The old account stays visible in the Account drop-down but is closed `[M]`.
3. Ads that ran on the old account stop, and what ran there is billed in the old currency `[M]`.
4. Payment methods available depend on the currency chosen `[M]`.
5. Advertisers on monthly invoicing cannot change currency after creation `[M]`.
6. If you did not choose Brazil as the country at creation you cannot later change it to Brazil, and if you did not choose BRL you cannot later change to BRL `[M]`.

By arithmetic `[I]`: because the old account closes and still counts towards the ad account limit in 2.3, a currency change also uses up one slot.

#### Receipts and the bill
Only an ad account admin can view receipts and manage billing information `[M]`. Receipts are under Payment activity in the left menu of Billing and payments; choose the date range first `[M]`. Download one receipt with Download under Action, or use the Download menu for one PDF covering all transactions in the range; the billing report can also be a PDF `[M]`. Downloading is available only on desktop `[M]`. To find one charge, search its reference number, shown on the card statement `[M]`. A receipt cannot be addressed to a different customer `[M]`. Edits to account name, email or bill-to address apply only to future receipts `[M]`. Every receipt shows a VAT total, even when no VAT was charged; VAT charges are viewed in the Billing section `[M]`. The module already notes that clicks and impressions on a receipt can differ from Ads Manager; the new pages repeat this for Meta Business Suite `[M]`.

Sources: F1596–F1603, F1555–F1563, F1566, F1519, F1515–F1518, F1520–F1526, F1527, F1531–F1533, F1538–F1543, F1534–F1537, F1633–F1645, F1579–F1583, F1505–F1514, F1491

### 2.10 Ad review and delivery statuses: additional facts
**Module section:** [00 — Foundations, section 2.10](00-foundations.md) · **What changed:** more detail on restrictions, deactivation and identity checks

#### Deactivating an ad account
Deactivating an ad account stops all active ads and prevents new ads being published `[M]`. It can be done on desktop only, from Ad account settings in Meta Ads Manager, by clicking Deactivate ad account on the confirmation screen, which optionally asks for a reason `[M]`. It can be reversed by reactivating; a *disabled* account (disabled by Meta) is reactivated by appeal instead `[M]`. Deactivation may be delayed if an outstanding balance cannot be charged; check the balance in Billing and payments, and if deactivation still fails more than two working days after paying, contact support `[M]`.

#### Identity and authorisation checks
For election or political ads, to confirm identity you can submit one government ID or two non-government IDs; the document must be issued by the country you want to target `[M]`. Meta normally stores submitted IDs for up to one year to help detect impersonation and fake IDs, and you can shorten that to 30 days in identity settings `[M]`. Identification documents should be reviewed within 48 hours and disclaimer reviews typically complete within 24 hours `[M]`. Disclaimers must name the organisation or person paying and do not replace legally required disclaimers `[M]`. Linking ad accounts for disclaimers requires accepting the Terms; resetting linked accounts removes all selected accounts and disclaimers you set up `[M]`.

Eligible advertisers apply for some authorisations (the page read concerns cryptocurrency ads) in the Authorisations and verifications tab of Meta Business Suite `[M]`. The page says some reviews take longer than usual, eligibility signals can change, and sharing an authorisation with another ad account requires at least one approved submission `[M]`. The two sources agree once read together: that tab is where eligible advertisers apply to run cryptocurrency ads, not where monthly invoicing is requested; Meta decides invoicing eligibility from account data `[M]`. Ads must also not promote products prohibited under the Prohibited commercial practices or Financial and insurance products policies `[M]`.

Sources: F1654–F1663, F1590–F1595, F1696–F1698, F1721–F1723, F1689–F1695

### 2.11 Meta Business Agent: setup and agent types (new), API-level facts
**Module section:** [00 — Foundations, section 2.11](00-foundations.md) · **What changed:** new feature

**Meta Business Agent** is an AI agent that answers consumers' messages for a business on WhatsApp and, per the usage-insights page, Instagram `[M]`. These pages are for developers who connect the agent to their own systems. A reader who only uses the settings screens can skip to 2.13.

#### Getting access (API key and versions)
The generated token is shown only once and must be saved securely `[M]`. A token without the `whatsapp_business_messaging` permission is rejected with HTTP 401 `[M]`; a token with messaging but not management permission authenticates but reads return no data `[M]`. Without acceptance of the terms, calls return HTTP 403 rather than empty data `[M]`. Omitting the X-API-Version header makes a request use the oldest supported version, 1.0.0 for older endpoints, so set 2.0.0 explicitly `[M]`. Thread control calls are the exception: that header is optional and accepts only 1.0.0 `[M]`.

#### Quickstart facts
The quickstart itself needs no billing, app subscription, webhook fields or consumer allow list `[M]`. Onboarding has one body field, catalog_id, which applies only to Instagram agents; a 201 response confirms creation `[M]`. Wait about one minute before the first message, because data preparation runs asynchronously `[M]`. Omit conversation_id to start a new test conversation; pass the returned value to continue it `[M]`. Errors: 400 means entity_id is not a valid phone number ID or user_msg is missing; 404 means no agent is onboarded on that number; connector calls return 400 until onboarding completes because the connector workspace does not yet exist `[M]`.

#### Going live: audience, allow list and rollout
**ai_audience** decides who the agent answers. EVERYONE (the default) applies to all consumers and ignores the allow list; ALLOWLISTED_ONLY limits replies to consumers on the list `[M]`. Setting EVERYONE requires a payment method; without one the settings call fails with HTTP 400 `[M]`. Allow-list entries are E.164 phone numbers (for example +15551234567); the list holds at most 20 numbers per WhatsApp Business phone number, and more returns HTTP 400 with the maximum in the detail `[M]`. Entries use consumer_phone_number or consumer_instagram_username, not both `[M]`.

Safe order of steps (the pages' order): add allow-list entries, set ALLOWLISTED_ONLY, read it back to confirm, and only then set rollout.enabled to true `[M]`. A rollout limited to an allow list is still live and can move traffic from an existing primary integration to standby, so prepare existing integrations and choose the agent's messaging primaries in Conversation Routing first; if enablement reports "Conversation routing setup required", make that choice in Meta Business Suite, and a failed attempt does not replace the existing routing `[M]`. Audience settings do not override entry-point routing or thread ownership `[M]`. Subscribe the app to the messages and messaging_handovers webhook fields to receive inbound messages and ownership events `[M]`.

#### Thread control: who answers
A conversation thread has one owner at a time. While your app holds control, the agent stops replying and your team answers in the same conversation `[M]`.

| Action | Who can call it | Effect |
|---|---|---|
| take | Only the business configured as the escalation partner for the number | Acquires control from the current owner; the previous owner gets control_taken; metadata is an optional string of at most 2000 characters; sending both to and recipient is rejected `[M]` |
| pass | The current owner | With control_pass.target_role ai_agent, hands the thread to the enabled agent; with control_pass omitted or targeting escalation, it goes to the escalation partner; it can also target the primary for a messaging entry-point role; the new owner gets control_passed; an escalation partner passing to itself is rejected `[M]` |
| release | Whoever holds control | Returns the thread to idle (succeeds if already idle); no new owner and no messaging_handovers notification; the next inbound message follows entry-point routing `[M]` |

An integration keeps control until an ownership change or idle timeout, even if it stops sending messages `[M]`. An app gets standby copies of a thread owned by someone else only if routing grants it visibility and it subscribes to the standby field `[M]`. On these endpoints the path parameter is named phone_number_id, not entity_id `[M]`. Handoff needs two pieces: the handoff policy in agent settings and thread control; without both, customers are acknowledged and then abandoned `[M]`.

Sources: F1218–F1222, F1415, F1239–F1248, F1224, F1234–F1238, F1281, F1291–F1292, F1295, F1294, F1249–F1252, F1321, F1223, F1225–F1233, F1317–F1320, F1390–F1394, F1345, F1388–F1389, F1453, F1443

### 2.12 Business Agent roles: sales, support and leads (new), connector and tool facts
**Module section:** [00 — Foundations, section 2.12](00-foundations.md) · **What changed:** new feature (build rules)

The published guides for five use cases (reservations, support, lead generation, post-purchase support, single-item purchase) share one pattern. A **connector** links the agent to a business system over the internet; a **tool** is one operation on that system that the agent may call.

#### Connector rules
- The connector's base_url must be publicly reachable over HTTPS; localhost and private network addresses should not be used `[M]`. auth_type is API_KEY, OAUTH2_CLIENT_CREDENTIALS or NONE; the guides use API key `[M]`.
- Connector and tool names may contain only letters, numbers and underscores `[M]`. Creation returns an id that you must save to create tools `[M]`. One connector per system is allowed, each with its own credentials, and the agent chooses between tools `[M]`.
- Each tool needs a name, a description, user_auth_required and a request_definition (the outbound HTTP call); inputs go in path_parameters, query_parameters, headers or body; path parameters are always required; required body fields are listed under body.required `[M]`.
- Meta waits up to 30 seconds for every connector tool call; this cannot be set per connector or tool. A gateway or serverless platform in front of your endpoint may cut calls at a shorter limit, such as 29 seconds `[M]`.
- Connector tools have no idempotency key (a repeat-safe request marker; see the API section), so protect writes on your own backend: a retried create_reservation can book two cars `[M]`.
- WHATSAPP_PHONE_NUMBER is a macro that fills the consumer's number at runtime; validate it on the server so a guessed booking reference returns nothing `[M]`.

#### Knowledge and settings the guides rely on
FAQ entries need both a question and an answer, and PUT on an entry replaces the whole entry, so send both even if one changed `[M]`. Uploaded knowledge files cannot be updated: delete and re-upload `[M]`. Website knowledge is a snapshot taken at crawl time, so re-crawl after material changes; limit crawls with subdomain and URL-pattern fields because a whole retail site pulls in thousands of pages, and for retail target help and size-guide pages `[M]`. Catalog availability means a variant is listed, not in stock; live stock and price should come from a tool such as check_stock `[M]`. The retailer SKU must match between catalog and commerce system `[M]`.

#### Patterns by use case
| Use case | Rules in the guides |
|---|---|
| Reservations | Gather dates and location first; quote the total, not only the daily rate; no seat or multi-select booking (class-level only); no in-thread payment outside Brazil and India, so payment is a checkout link or at the counter; build the link on the server; hand off to a person when money is taken or damage is involved `[M]` |
| Customer support | Create tickets for damage, missing items, payment disputes, refund decisions and anything outside documented policy; do not start returns for damaged or missing items; never guess a line_item_id for multi-item orders; list escalation triggers explicitly; decide out-of-hours behaviour before launch `[M]` |
| Lead generation | Keep the package list to five or fewer; keep the coverage tool response small; the required array on the lead submission tool is the specification of a complete lead; alert on the lead write tool and reconcile lead counts against the CRM weekly `[M]` |
| Post-purchase support | get_booking before change_booking; never guess leg_id; the refund tool only reports on an existing refund; upload fare rules as files `[M]` |
| Single-item purchase | One catalog item per sellable variant with shared item group; create_order only after the shopper confirms variant and total and stock is available; quantity defaults to 1 `[M]` |

Dates are captured with a flow interactive message because no standalone date-picker exists; a numeric flow_id is required for flow components and rejected for others; a flow instruction can be enabled only after its Flow is published `[M]`. A carousel quick reply shows 2 to 10 cards, each with an image and a caption of up to 160 characters `[M]`.

#### Monitoring connectors
Connector logs cover the last 7 days, and a requested range cannot exceed 7 days `[M]`. They need whatsapp_business_management as well as messaging; a token with only messaging gets 200 with an empty body `[M]`. By default each entry is one error event; summary_only=true gives one failure pattern per entry; include_stats=true adds success rate and latency; tool_id filters to one tool `[M]`. Monitor write tools separately, because a healthy overall rate can hide a write that always fails; set alerts on writes during peak periods `[M]`. Track the share of conversations handed off and the time to first human reply together with resolution rate `[M]`.

Sources: F1307–F1309, F1375–F1380, F1342, F1343, F1363, F1406–F1408, F1424–F1430, F1310–F1312, F1322–F1328, F1356–F1362, F1373–F1374, F1421–F1423, F1463–F1469, F1483–F1484, F1326–F1327, F1334–F1340, F1346–F1355, F1364–F1366, F1381–F1387, F1395–F1401, F1405, F1409, F1418–F1419, F1431–F1437, F1444–F1448, F1401, F1470–F1471, F1466

### 2.13 Business Agent cost, usage and troubleshooting (new), budget and insights facts
**Module section:** [00 — Foundations, section 2.13](00-foundations.md) · **What changed:** new feature (agent budget, usage insights, errors)

#### Agent budget
An **agent budget** caps what the agent may consume over a period; when a cap is reached the agent stops replying until the window rolls over `[M]`. Rules from the reference:

1. time_window is one of one day, seven days, fourteen days or thirty days `[M]`.
2. If several budgets are set, whichever is reached first applies `[M]`.
3. Two budgets with the same unit type, time window and campaign period are rejected; the same unit type and window may repeat for consecutive campaigns if each covers a different campaign period `[M]`.
4. A POST replaces the full set, so any budget left out is removed; send back the budget_id to keep or edit one, and leave it empty for a new one `[M]`.
5. end_date is required when start_date is set and cannot be earlier; end_date alone keeps a rolling-window budget until that day `[M]`.
6. Send X-API-Version 2.0.0 `[M]`.
7. Reads and replacements are each limited to 1,000 per hour per app and entity_id pair; then 429 until reset. That call limit is separate from the spend budgets `[M]`.

*Example* `[I]`: budgets of one day and thirty days on the same agent: if the daily cap is hit on day 3 the agent resumes on day 4; if the thirty-day cap is hit first it stays silent until that window ends.

#### Usage insights
The usage endpoint returns one entry per time bucket at HOUR, DAY or MONTH, with one hour the minimum `[M]`. start is a required inclusive Unix timestamp in seconds; end is required and exclusive, so a DAY query ending at midnight June 4 returns June 1 to 3 `[M]`. For MONTH, start must be the first day and end the last day of a month in the billable account's timezone; buckets follow that timezone, so a day can be 23 or 25 hours at daylight saving changes `[M]`. channels accepts whatsapp or instagram (both if omitted); metric_types accepts billable_messages, billable_tokens and cost (all three if omitted; an excluded cost is left out, not null) `[M]`. Usage not recorded by billing and estimated costs are excluded `[M]`. Existing clients must repeat Embedded Signup so their tokens gain business_management; new tokens are not needed `[M]`. The limit is 1,000 requests per hour per app and entity_id `[M]`.

#### Testing before launch
Each Conversation Turns step is an LLM_CALL or TOOL_CALL with status SUCCESS, ERROR or TIMEOUT and latency_ms; turns with malformed records may be left out, so a missing step is weaker evidence than a present one `[M]`. Tool Call Insights roll up daily, so the latest day may be incomplete, and a query spans at most 30 days `[M]`. An eval case has a scenario, an optional max_turns and success_criteria; a completed job returns average conversation and turn scores from 1 to 5; the stage "done" is terminal, not "insights" `[M]`. A phrase that must never appear goes in never_say_phrases; matching replies are withheld, so test paraphrases and check what the consumer sees `[M]`. Re-run the eval suite before shipping changes to instructions, knowledge or a connector `[M]`. When two instructions claim priority for one trigger, merge them into one with ordered steps `[M]`.

#### Troubleshooting table
| Symptom | Meaning and fix `[M]` |
|---|---|
| 429 | Back off per entity_id, not globally |
| 403 | Terms not accepted, or token not authorised for the business or entity; Tech Providers and Solution Partners must also accept the Tech Provider Terms in the Developer Portal |
| AUTHORIZATION_CHECK_FAILED | Credentials valid but lacking permission or scope |
| 404 on settings update | No agent onboarded for the number, or it was deleted; onboard first |
| Connector EXPIRED | OAuth token or API key expired; rotate credentials |
| Connector ERROR | Read error_message, check base_url reachable and credentials valid |
| Any failed call | Log fbtrace_id for support; the request ID is in X-FB-Request-ID on every response, including empty ones |

Sources: F1253–F1265, F1257–F1259, F1266–F1280, F1267–F1269, F1283–F1290, F1299–F1300, F1301–F1306, F1311–F1312, F1315, F1293, F1302–F1303

### 2.14 CRM and commerce integrations at account level (new): additional facts
**Module section:** [00 — Foundations, section 2.14](00-foundations.md) · **What changed:** new feature (setup rules, limits, error causes)

#### The Conversion Leads app for Salesforce
The **Conversion Leads app** is an app installed inside Salesforce (a customer relationship management system, CRM) that sends the stage changes of a lead or opportunity back to Meta as events, so Meta learns which leads became customers `[M]`. Why this matters `[I]`: an ad can generate cheap form-fills that never buy; only stage events tell the delivery system which leads were worth finding.

**Setup requirements.**
1. A **CRM dataset** in Events Manager (some Meta screens call a dataset a Pixel): Events Manager, Connect data, CRM, Next, Create new dataset `[M]`.
2. Approving the app's access request needs the Meta business admin role `[M]`.
3. Only the datasets selected during connection appear in the Dataset ID list in the app settings `[M]`.
4. After installing or upgrading, an admin holding the Admin permission set and Modify All Data must open the Home tab once to schedule the job `[M]`.
5. A sandbox install still sends real events to the connected dataset, so use a separate test dataset `[M]`.

**When events leave Salesforce.** Standard users' events are queued and a scheduled job sends them every 15 minutes; users with Modify All Data send immediately `[M]`. The job runs as the admin who most recently opened the Home tab with those permissions `[M]`. Do not give standard users Modify All Data or admin access to make events flow, since the queue exists to avoid that `[M]`. Setup, then Scheduled Jobs, should show four jobs (CAPIEventJob_0, _15, _30, _45) submitted by an active admin `[M]`. A test event from a standard user appears only at the next :00, :15, :30 or :45, and each Instant Form allows only one test lead at a time `[M]`. Each CAPI Event Queue record has a Status of Pending, Syncing, Synced or Failed, plus Error Type and Error Message `[M]`.

**What is sent, and what is not.** The app works only with the standard Lead and Opportunity objects; changes to Contacts or other objects send nothing, and Opportunities created directly without converting a Lead send no events `[M]`. The Lead Event name field (default Status) and the Opportunity Event name field (default StageName) are free-form fields holding your stage names `[M]`. Stage values are sent as custom event names, so they need not be renamed to standard events such as Purchase `[M]`. To send a combined or cleaned stage name, fill a custom text field with a record-triggered Flow and map it as Event name `[M]`. No event is produced if a profile hides the field mapped as Event name, or if the editing user cannot see the related Lead record (no Opportunity event) `[M]`.

**Matching fields.** Map at least one customer information field so Meta can match events `[M]`. Map Click ID if you store the fbc value for website leads `[M]`. Phone numbers need a country code; for U.S. zip codes use only the first 5 digits; for UK postcodes use area, district and sector format; Country is a 2-letter code; External ID must match the format used in other channels `[M]`. Lead ID and Click ID are sent unhashed `[M]`. If one dataset was chosen and a Lead ID or Click ID field is found, the app saves dataset, event fields and that field automatically; other settings such as Email and Phone apply only after Save `[M]`.

**Diagnostics.** Coverage bars change colour at 50% and 80% coverage; a message that Meta has received no recent CRM events for the dataset means just that `[M]`.

#### Zapier and BigQuery routes
With Zapier, the Time of customer event field takes a Unix timestamp of when the CRM updated the record; if the CRM has none, leave it empty and Zapier uses the upload time `[M]`. Meta recommends sending the Facebook lead ID and as many customer information parameters as possible, and at least one must be selected; Zapier errors when none is set or the combination is too broad `[M]`. Some CRMs expose only a limited property set by default, so extra properties may need to be added `[M]`. Publish the Zap only after the test event succeeds `[M]`. For the Signals Gateway BigQuery connection, the table must have a schema with a single JSON-type field named data, and a JSON key must be created for the service account `[M]`.

#### Commerce platform partners and feeds
A **third-party platform** that sells for other merchants must onboard sellers through Facebook Business Extension (FBE), hold an access token for each seller shop, and let sellers set up and edit onsite Shop settings: Return Settings, Legal Info, Bank Account info and Tax Info `[M]`. Partners submit the integration for MBE Integration Review (the pages use MBE without expanding it) `[M]`. Webhooks are required for any partner that wants an App Store listing; the fbe_install webhook is subscribed automatically once the FBE webhook exists `[M]`. On an install notification store the access token and type and record the assets granted; on uninstall disable the features your app implements for that seller; if one asset is missing disable only that feature `[M]`. Sellers change their setup through the MBE management view; both ways of opening it must show a button that opens its window `[M]`. A seller shop can have only one app registered for order management; removing it requires the Facebook partnership contact `[M]`. The redirect_url must match the app's base domain set in the App Dashboard under Settings, Basic `[M]`. In the on-behalf-of onboarding flow, a client with no Business Manager must create one first, and the Step 2 token call needs an appsecret_proof, a sha256 hash of the access token keyed with the app secret; calls without a valid one are rejected `[M]`. Facebook or Instagram Shops can be set to Staging mode in Commerce Manager, where only admins can see them `[M]`.

Validation checks include: a test catalog linked to the test CMS ID, a fully onboarded test shop visible to the admin, Facebook login permission for the CM + OBO route, at least one regularly running scheduled feed, both Batch API calls implemented, new test orders received by pull or webhook, a shipped order showing a tracking number, a cancelled order showing cancelled items, and the finance payout endpoint pulled regularly `[M]`.

**Feeds.** A scheduled feed needs a file at a URL Meta can reach, public or behind basic authentication `[M]`. Save the feed ID, needed for upload status, errors and schedule changes `[M]`. The name is required, country defaults to US, and omitting the schedule creates an upload-only feed `[M]`. deletion_enabled defaults to true, making a *replace* feed: items Meta created from it are deleted when missing from the new file; false creates and updates but never deletes `[M]`. A schedule interval is hourly, daily, weekly or monthly; hour (0 to 23) is required for all but hourly, day_of_week for weekly, day_of_month (1 to 31) for monthly; timezone defaults to America/Los_Angeles `[M]`. Scheduled feeds cannot fetch more often than hourly; faster inventory updates need the Catalog Batch API `[M]`. A one-time upload from a server with basic authentication also needs the username and password fields `[M]`. update_only=true creates and updates but does not delete; the example updates price and a custom label for 100 items by uploading only id, price and custom_label_0 `[M]`. Check errors and warnings after every upload; the full error report is ready when report_status is WRITE_FINISHED or PARTIAL_WRITE_FINISHED `[M]`.

**Supplementary feeds** only update existing items, never create or delete them; they need ingestion_source_type (PRIMARY_FEED or SUPPLEMENTARY_FEED) and primary_feed_ids and the catalog_management permission `[M]`. One supplementary feed can attach to many primary sources, but each primary source can have only one `[M]`. It can update only fields for which it has priority; a field kept by another source returns the warning property_blocked_by_source_prioritization_processor naming that source `[M]`.

#### Managed Partner Ads
**Managed Partner Ads** lets a *marketplace* (a business that hosts many sellers) run ads for its sellers through campaign templates `[M]`. Onboarding a seller by an eligible vendor_id sets up the seller's catalog segment filtered by vendor_id, and returns an ASYNC_SESSION_ID at once; poll it until COMPLETED or FAILED `[M]`. Deletion works the same way, needs an appsecret_proof built from the marketplace's token and app secret, is blocked while the seller has active campaigns, and frees the vendor_id for reuse `[M]`. A lookup finds a seller's child Business ID from its vendor_id `[M]`.

A template has four components: two ad sets (one retargeting, one prospecting) and two ads `[M]`. The default template is global and usable for any seller at any time; the marketplace can set its primary text and UTM parameters; use_marketplace_template true runs seller ads on it `[M]`. Each seller can have one custom template; use_seller_template true applies it; the marketplace can change its components at any time `[M]`. Creating a custom template requires a Producer Business Manager, a Collaborative Ads ad account, carousel source ads with no static overlays, images or videos, and all four components `[M]`. Maximum spend per ad set is a percentage of the total campaign budget, split equally by default and changeable; budget is spread in real time by performance, so actual spend can be lower; in bulk application the percentage can be overridden per seller `[M]`.

#### Content Lists (partnership ads)
The **Content Lists API** manages named lists of partnership ad content, identified by numeric Instagram media or Facebook post IDs `[M]`. A list belongs to one asset and holds at most 50 items; changing lists needs the Partnership Ads Hub permission to manage lists on that asset `[M]`. A GET returns lists sorted newest first by last update, only list_id unless more fields are requested; content limit is 1 to 50 (default 25); paging moves forward only with paging.cursors.after `[M]`. POST without list_id creates (201, list_name required); with list_id it updates (200) and must include list_name, add_content_ids or remove_content_ids; each array holds up to 50 IDs and an ID cannot be in both `[M]`. Capacity is checked as current count plus adds minus removes, and every requested ID counts, including skipped ones; removes apply before adds, and one failed ID does not stop others `[M]`. Skip reasons: already_on_list; unresolvable_upac (not usable partnership content) `[M]`. Errors: 400 invalidRequestParam, 403 noPermissionOnBusiness, 403 insufficientScope (instagram_basic missing, or no brand permission), 409 listAtCapacity `[M]`.

Sources: F1007–F1039, F1040–F1048, F979–F1006, F951–F978, F1101–F1128, F1055–F1077

### API access: idempotency, webhooks, errors, history and AI connectors (new)
**Module section:** [00 — Foundations, sections 2.3 and 2.6](00-foundations.md) · **What changed:** new features and limits

#### Creating an ad and retrying safely
Creating an ad needs adset_id (the ad set it runs under) and status: ACTIVE launches it, PAUSED keeps it inactive until setup is done `[M]`. An **idempotency key** is a unique label you attach to a create request so a retry cannot create a second copy. Send it in the X-Client-Idempotent-Key header `[M]`. Rules:

- Create requests only; update, delete and batch requests ignore it or do not support it, so do not send it on a batch `[M]`.
- A retry with the same key within 7 days returns the first ad; the key expires 7 days after first use and a later request is processed as new `[M]`.
- Keys are 1 to 128 characters of letters, digits, hyphens and underscores, case-sensitive; longer keys are rejected `[M]`.
- Reusing a key with different parameters is rejected; parameter order does not matter `[M]`.
- Validation-only requests do not save the key but are checked against saved ones, so send no key with them `[M]`.
- Generate a unique key per create request (for example a UUID v4), store it durably, reuse it on every retry, and do not send retries in parallel `[M]`.

#### Webhooks for ad accounts
An ads webhook pushes changes to your server. It needs a registered Meta app with an app secret, an HTTPS callback that accepts GET and POST, and ads_read or ads_management permission `[M]`. Two calls are needed: the subscription call (app access token, fields = comma-separated field names) activates the webhook but delivers nothing; the subscribed_apps call names the ad accounts and checks you can manage them, and only then do updates flow `[M]`. When the subscription is created Meta sends one GET; the endpoint must check hub.verify_token and reply 200 with the exact hub.challenge, otherwise no subscription is created `[M]`. Each POST carries X-Hub-Signature-256, an HMAC-SHA256 of the raw body keyed with the app secret; reject requests whose signature does not match `[M]`.

#### Error codes that explain "why can't I save this"
| Code | Meaning `[M]` |
|---|---|
| 1487007 | Ad cannot be edited after its scheduled ad set's end date passed; set a future end date first |
| 1487033 | Campaign end date must be in the future |
| 1487056 / 1487566 / 1885088 | A deleted ad set, deleted campaign or archived ad can only be renamed; duplicate to change other fields |
| 1487929 | An ad may specify only one promoted object |
| 1487678 | App operating system must match the ad set's targeting |
| 1487901 | Example: daily budget under the USD 1.00 minimum |
| 1885272, 2446307, 2238055 | Budget below minimum; campaign spend cap below minimum; campaign budget below what covers all ad sets |
| 1885650 | Budget change blocked below a minimum that covers spending during the update, which can take up to 15 minutes |
| 1885621 | Only one budget level: ad set or campaign |
| 1885204 | Chosen optimisation needs automatic bidding; remove bid info or change optimisation |
| 1885183 | Creative post from a development-mode app cannot be used until the app is public |
| 1870090 / 1870092 | Accept the Custom Audience terms / Meta Business Tools terms before creating or editing an audience or ad set |
| 1340029 | A Dynamic Creative ad cannot be deleted alone; delete the parent ad set |
| 1404078, 2859015 | Account temporarily blocked from this action |
| 2607, 2654 | Unusable currency; custom audience creation failed |
| 3858152, 3858082 | Beneficiary and payer information missing; Standard Enhancements enroll_status must be set on or off |
| 3867105 | Some content cannot be used in a partnership ad |

Also: removing users from a Custom Audience is blocked when the rest would be too small to deliver `[M]`; when the Advantage+ Shopping Campaign cap is reached for a country, create the extra campaign as a standard conversions campaign `[M]`; some objectives need a website URL plus a call to action (2446383), a shop destination (2490372) and a valid destination type (2446509); components and child_attachments cannot both be given with interactive_components_spec (2446580); ad asset values must be unique (1815629); 1815694 means no permission; 1870219 allows only employer exclusions in account control `[M]`. An error with is_transient true is temporary: wait and retry; refresh tokens regularly and request correct scopes `[M]`.

#### Performance recommendations history
The history endpoint returns the account opportunity_score (0 to 100) per date, with ad_object_type campaign, ad_set or ad `[M]`. from_date defaults to 14 days before to_date and cannot be more than 45 days before it; to_date defaults to today but should be yesterday or earlier, since today and the latest two days may be missing; wider windows are rejected, so send several requests for longer history `[M]`. Errors: 5014020 bad date format (YYYY-MM-DD), 5014021 from later than to, 5014023 to today or later, 5014024 get_reason not true/false `[M]`. The changelog appears only when get_reason is true and makes responses larger and slower `[M]`. The real-time score and the historical trend can differ `[M]`.

#### Video upload specifications
Aspect ratio between 16:9 and 9:16; minimum width 1200 pixels; recommended 1280x720; frame rate 24 to 60 fps; H.264 or H.265 (VP9 and AV1 also supported); 4:2:0 chroma subsampling, closed GOP 2 to 5 seconds, fixed frame rate, progressive scan; audio AAC-LC, stereo, 48 kHz, 128 kbps or higher; up to 10 GB recommended `[M]`. Uploads send file_size in bytes; a URL source must be public http or https (authentication-protected URLs are not supported); offset is 0 unless resuming; offset 0 restarts `[M]`. video_status is ready, processing, expired or error; uploading_phase is not_started, in_progress, complete or error `[M]`. For Instagram story ads whose creative is not 9:16 and is converted, the generated background colours can be edited; url_tags help tell campaigns and objects apart; optimisation goals depend on the objective and billing_event on the goal `[M]`.

#### Product set recommendation and Threads reply moderation
For a product showcase preview, ad_url is recommended and the strongest matching signal; recommendation_status is SUCCESS, NO_CATALOGS, INSUFFICIENT_CONTEXT or ERROR `[M]`. Reasons: NO_SUGGESTION_AVAILABLE means change the destination URL or catalog setup; NOT_ENABLED means retry later; TEMPORARY_FAILURE means retry with backoff `[M]`. It returns one or two product sets, best first; the All Products set is always NEEDS_CONFIRMATION and used only if chosen `[M]`. To use a set, set creative_sourcing_spec.associated_product_set_id and product_extensions.enroll_status to OPT_IN (OPT_OUT keeps it off) `[M]`. Hiding or adding replies to Threads ads needs ads_management; hide is true to hide and false to unhide `[M]`.

#### Meta developer-tools and ads AI connectors (MCP)
An **MCP server** (Model Context Protocol, a standard way for an AI assistant to call a service's tools) lets an assistant act on Meta through a connector `[I]`. The ads connector help guide covers set-up without a Meta app, and with ChatGPT you enter your Meta developer app ID as OAuth Client ID in Advanced OAuth Settings `[M]`. For the developer-tools server, the Manage scope includes Read plus creating, updating and deleting webhook subscriptions, sending test payloads and adding a permission to App Review `[M]`. A test payload makes Meta deliver a real event to your callback, so it needs Manage and a field in an active subscription; subscribing needs a live HTTPS callback that passes verification `[M]`. A create attempt counts toward the daily limit before it runs, so declining the confirmation still uses a call `[M]`. devtools_app_review_manage needs Manage and an app admin role and never submits App Review, grants access, turns on Standard access or adds use cases `[M]`.

Sources: F1162–F1164, F1181–F1194, F1080–F1092, F1129–F1161, F1209–F1210, F1195–F1208, F1165–F1180, F1050–F1054, F1093–F1100, F1078–F1079, F883–F884, F1211–F1217

## Practitioner evidence on these changes

#### Account standing and access
Two trade articles dated 2026 add practical points that agree with Meta's pages and add numbers or habits the module lacks.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Ryze (vendor of ad tools), 13 May 2026 | Tools that change ads need an ad account role that allows edits; reporting tools need read access only. | Written about third-party tools reading Meta ads; region not stated | Matches the permission split in F14 (`ads_read` versus `ads_management`) in part; no Meta page found says it in role terms |
| Relevant Audience (agency blog), 29 October 2026, quoting Meta | A policy-disabled ad account that stays ineligible for reinstatement for 6 months can no longer be reinstated. | General; region not stated | Agrees with the standing rules in the module; a Meta page states the 6-month figure: after six months of ineligibility the account cannot be reinstated [M] ([source](https://www.facebook.com/business/help/968402779873601)) |
Sources: F85, F86

#### Business setup
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Relevant Audience (agency blog), 29 October 2026 | Keep at least two admins on a business so work continues if one admin's profile is restricted from advertising. | General; region not stated | Consistent with the account-restriction rules in the module; Meta's pages give no such advice |
Sources: F155

#### Access and account restrictions
Practitioner material is thin and mostly agrees with the official pages.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency article, 29 October 2026 | To request an ad account review in Business Support Home you must be an admin on that account | General; region not stated; quotes the platform | Partly supported: the official pages require admin or full control for account-level actions |
| Same article | When a Business Manager is restricted, every ad account it owns usually stops at once and new ones may be blocked | Opinion; general | Partly supported: the module says a restricted portfolio cannot advertise |
| Community forum, September 2024 | A merchant whose payment method was suspended was told on a second contact that the payments account would not be re-enabled; a reply suggested requesting review from Account Quality | One ad account; 2024; no outcome reported | New; the review suggestion matches the module's account-quality path |
| Agency blog, 13 July 2026 | A new portfolio may initially create one ad account, with the limit rising after ads run and a payment is made | Opinion; no period or region | Partly supported: official pages say new portfolios may lack features at first, with no number |
| Agency blog | An agency needs permissions across the Instagram account, Page and ad account | Quotes Meta | Agrees |

Sources: F526–F531.

#### Ad review and delivery statuses
Two vendor blogs give opinions without test data; both are consistent with the module's cautions about restrictions.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog on optimisation rules, 13 May 2026 | Recommends reviewing and updating ad optimisation rules every quarter (opinion) `[P]` | No region given | No official page gives a schedule; new information. The rules table is in section 2.6 |
| Vendor blog on banned ad accounts, 15 November 2026 | A single rejected ad usually affects only that ad, but repeating similar non-compliant ads can lead to account-wide restrictions (opinion) `[P]` | No sample or region given | Agrees with the module, which says severe or repeated violations can restrict accounts |

Sources: F657, F788.

#### CRM and measurement
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Triple Whale (vendor) blog, 18 February 2026 | Lists an active ad account in good standing, enough expected conversions and proper conversion tracking as requirements for a conversion lift test (opinion, no own data) `[P]` | Region not given | Partly supported by official pages; the conversion-count threshold is not given here |

Sources: F881.

#### Accounts, billing and appeals
Practitioner sources mostly repeat Meta's 48-hour review figure and add informal timing and conduct advice. Vendors named here sell ad or automation tools.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Shopify community poster, 2024-09-08 | Support said the account and payments were reactivated, which the poster says was false; support said it could not verify the suspended payment method | One account, payment method suspended `[P]` | New; no official page describes support's handling |
| Community reply, same thread | Escalate through Business Help Center with screenshots and proof the method is valid | Opinion, no outcome `[P]` | Fits the official support route in part |
| WinningHunter vendor blog, 2026-11-15 | Restriction reviews usually finish within 48 hours; appeals reported to take days or weeks | Quotes Meta; advertiser reports without sample `[P]` | The 48 hours matches the module; the longer reports are new |
| Relevant Audience article, 2026-10-29 | Appeal review typically 48 hours; unused prepaid funds on a policy-disabled account may be forfeited after 6 months of ineligibility for reinstatement where law allows; reviews are limited in number and the decision final; after a successful appeal ads must be turned back on manually; use the business's own payment method | Quotes Meta and gives opinion `[P]` | Agrees with the 48 hours; the other points add detail not on pages read |
| TechWyse blog, 2026-07-13 | New accounts typically start with a USD 25 to 50 daily spending limit; currency and time zone often cannot be changed later | Opinion, no region `[P]` | Time zone/currency agrees with the 2.9 currency rules; the starting limit is new |
| Single Grain, undated | One partnership ad code can be used by up to two advertisers at a time | Quotes Meta's content-level permissions guide `[P]` | New |
| Get Ryze (vendor), 2026-05-13 | Example rule: turn off ad sets when cost per result is above 2x target and spend above 3x target, last 3 days, run continuously; review rules and connected apps weekly | Opinion `[P]` | Fits the rule options in 2.6; thresholds are one person's choice |
| Get Ryze, same date | No scheduler can post into Facebook Groups since 2024-04-22; one private reply per comment; Zapier free plan 100 tasks a month and two-step Zaps; Buffer free 3 channels and 10 posts per channel; Hootsuite trial limits | Vendor article; prices checked 2026-10-28 `[P]` | New, not about ad delivery |

Sources: F1738–F1740, F1741–F1742, F1753–F1757, F1759, F1761, F1758, F1747–F1748, F1752, F1743–F1746, F1749–F1751

## Field hypotheses (untested)

#### Measurement setup (video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Event Match Quality on Meta Ads - What Media Buyers Should Know", answer quoted via NotebookLM | Sending customer information parameters through the Conversions API raises the rate at which events match to Meta accounts. | Send the same events with and without hashed email or phone and compare Event Match Quality in Events Manager | Agrees with Meta's description; no new fact |
| Video "How to Set Up Conversion API for Facebook Ads (2026) Meta Pixel + Event ID + Dedu", via NotebookLM | Setting up the Conversions API needs a Pixel ID and an access token generated in Events Manager. | Follow the steps in a test dataset and check events arrive | Agrees with Meta's setup pages; no new fact |
Sources: F87, F88

#### Partner access and asset sharing (creator video, [S])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "HOW TO: Partner Access in Meta 2026" | Each asset (Pages, ad accounts, catalogues, pixels, Instagram accounts, domains, datasets) must be assigned individually; partial access covers content, messages, community, ads and insights | Share with a test partner and check which assets appear | Not stated this way; the official page lists tasks, not this asset list |
| Video "How to Give Your Agency Partner Access" | Agency access is added under Business Settings, Users, Partners with the agency's business ID; permissions must be chosen per Page, Instagram account and ad account; creating a portfolio needs a business name and email | Follow the steps in a test portfolio | Agrees with the partner steps above |
| Video "How to Invite People" | Individuals should use one personal profile; temporary access can expire asset permissions; Meta recommends at least two admins; invitations must be accepted logged in to the recipient's personal account in the same browser | Check the invite flow and the Temporary access option | Temporary expiry is not on the pages read, except for the debugging user; two admins fits the Page advice only |
| Video "How to update business asset access" | Asset categories are Pages, Instagram, ad accounts, apps, datasets, catalogues, domains and WhatsApp accounts; roles are set per category tab | Open each tab | Consistent with the assign-access pages |

Sources: F532–F549.

#### Pixel and consent (AI assistant, [A])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer (undated) | From 3 August 2026 a new Pixel added with Google Tag Manager is asked during setup about automatic events | Add a Pixel through a tag manager and watch for the prompt | A Meta Help page notes (dated 3 August 2026) that for new pixels set up through Google Tag Manager, a screen after setup asks whether to turn on automatic events [M] ([source](https://en-gb.facebook.com/business/help/555177831677798)) |
| Meta AI answer (undated) | Under the Business Tools Terms, visitors must give all necessary cookie permissions before their data is shared with Meta | Read the terms | Not in the pages read for this section |

Sources: F524–F525.

#### Video claims to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Event Match Quality on Meta Ads - What Media Buyers Should Know", quoted through NotebookLM | Personally identifiable information parameters can only be sent safely through the Conversions API, not browser-level tracking `[S]` | Compare event match quality on the same events sent by Pixel only and by Pixel plus Conversions API; read the hashing rules in [02-signals](02-signals.md) | No platform fact in this part covers it; the Salesforce app hashes fields with SHA-256 before sending, which is consistent with server-side handling |

Sources: F882.

#### AI-assistant answers to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer citing the Help Centre | Advertisers are not notified of a re-review unless an approved ad is found to violate standards, then it is rejected and delivery stops `[A]` | Watch the Delivery column and email for an ad known to be re-reviewed | The module says live ads can be re-reviewed; the notification detail is not on a page read |
| Meta AI answer on Help Centre troubleshooting | To exit Learning limited: increase budget, broaden the audience, raise the bid or cost goal, or consolidate overlapping ad sets `[A]` | Change one lever at a time and watch the status | The module says Learning limited is not a penalty; these levers match its explanation of too few results `[I]` |

Sources: F656, F824.

#### Event quality and access (creator videos `[S]`)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video: Event Match Quality on Meta Ads | EMQ ranges from 0 to 10 and uses customer data sent in the last 48 hours | Compare the score in Events Manager across a day of changed data | Meta's page says scored 1 to 10; 48-hour window not confirmed |
| Video: Meta CAPI EMQ | Meta raised a minimum EMQ threshold to 7 in 2026; below 7 campaigns are throttled in competitive auctions | Hold other things fixed and raise the score above and below 7 | Meta publishes no such threshold; its page says only matched events are used and better match gives better results (disagrees) |
| Same video | Email plus phone, FBC, FBP and external ID lifts the score above 7 | Add fields one at a time and read the score | Partly supported: Meta says send more customer information |
| Video: CAPI deduplication | Events match when name and event ID are the same in Pixel and Conversions API; events more than 48 hours later expire the window | Send paired events at different delays | Agrees with Meta's deduplication guidance |
| Videos: partner access, 2026 | Partner access is given by entering the partner business ID under Partners; Business Suite sign-in is at business.facebook.com with personal Facebook credentials; staff can get campaign access without payment control; asset access is edited under People | Follow the steps on a test portfolio | Agrees with 2.3 and the Partners steps above |

Sources: F1762, F1767–F1771, F1763–F1766

#### AI-assistant answers `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer | Up to 24 campaigns per app for iOS 14+ campaigns in Ads Manager | Create campaigns for one app until Ads Manager refuses | Quoted help article not read |
| Meta AI answer | An approved ad may not be reviewed against all policies before it gets impressions and can be re-reviewed any time | Watch status history of a live ad | Agrees with the module: ads can be re-reviewed while live |

Sources: F1736–F1737

## What is still not known

- Meta's pages give no date for most of the error-code changes listed in section 0, so when each took effect is not known.
- The rollout schedule and eligibility rules of the MCP server and brand suitability controls are not published. For video ads in Instagram search, a Meta page lists a gradual rollout from 6 October 2026 for eligible accounts, with single-video and carousel-video creatives on the ig_search placement [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/out-of-cycle-changes/occ-2026.md)); which accounts are eligible is not stated.
- The maximum number of employer exclusions in account controls (error 1870220) is not stated.
- The 6-month reinstatement limit rests on a trade article quoting Meta; no Meta page found states it.

### 2.1 What advertising on Meta is, and where ads appear
**Module section:** [00 — Foundations, section 2.1](00-foundations.md) · **What changed:** new feature (Threads ads rules; media titles; Instagram-only accounts), new limit

The module's placement table lists Threads and Instagram search video ads only as dates. The facts below say what an advertiser must have in place to use them.

#### Threads ads: who can run them
**What it is.** **Threads** is Meta's text-based app; ads on it use an identity (the name and picture shown as the advertiser) like ads elsewhere `[M]`. Threads delivery is expected to be low, because Meta keeps ad volume deliberately small during testing, and some updates may not yet be available to every user `[M]`.

**What you need.** Ads on Threads require one of three kinds of Threads account: an Instagram-associated, an Instagram-backed or a Page-backed Threads account `[M]`.
- *Instagram-associated:* a real Threads account linked to an Instagram account. Whoever can create Instagram ads from that Instagram account can create Threads ads from it, and any ad account the person has access to, personal or business, can be used `[M]`. The Instagram account must be set up for Instagram ads, must have a profile image, and must not be private; if it cannot run Instagram ads, Threads ads are blocked `[M]`. API calls need a user token with `instagram_basic`, `threads_business_basic` and `pages_read_engagement` `[M]`. The ad creative must carry both `threads_user_id` and `instagram_user_id`, and the Instagram ID must be the account linked to that Threads account; `instagram_user_id` always goes inside `object_story_spec` (the field that holds the ad's content) `[M]`. The `connected_threads_user` endpoint returns an object containing only the `threads_user_id` `[M]`.
- *Instagram-backed:* a Threads identity created for an Instagram account. It cannot be logged into to manage posts. No ad accounts need to be assigned to it, and any ad account you can use works. Creating one when it exists returns the existing ID instead of a new one, and a GET returns an empty response when none exists. Its ID is then used as `threads_user_id` `[M]`.
- *Page-backed:* a Threads identity that copies the Facebook Page's name and picture and updates when the Page does. Each Page can have only one, so check for one first. It cannot be logged into either. Using it needs at least the Advertiser role on the Page, and `page_id` in the creative must be that Page `[M]`.

**Limits.** Threads ads support only image, video and carousel formats, and cannot be made from an existing Threads post `[M]`. Threads accounts created after 29 January 2026 must be added to the business portfolio by hand `[M]`.

**In Ads Manager.** Threads feed is a placement. It cannot be bought alone: it must be chosen together with Instagram feed or Facebook feed (at least one) `[M]`. The Identity section lets you pick the Threads profile if it is not filled in automatically. Ads Manager uses the Threads profile by default when one exists and is public; without one it falls back to the Instagram profile, and without that the Facebook Page. When new media setups become compatible with Threads, campaigns with the placement selected connect a profile automatically `[M]`.

**The page disagrees with itself on one point.** Meta's help page says matching usernames between Threads and Instagram will no longer be needed, and that ads can use different profile types without a Threads profile; the same page also says running Threads ads currently requires a Threads account whose username matches an Instagram account in the same portfolio. Both statements appear on the page, so treat the username match as possibly still required and check in your account `[M]`.

**Replies and comment control.** Through the API, replies to a Threads ad can be read and answered only if they are direct replies to the ad; replies to replies cannot be fetched or answered, and only text replies can be added `[M]`. Reading needs `ads_read` on the ad account; hiding, unhiding and replying need `ads_management` `[M]`. Supported ad types are single image, single video, carousel, Placement Asset Customization, static posts and existing posts; Advantage+ catalog ads, boosted posts and ads from Instagram-backed or Page-backed Threads accounts are not supported `[M]`. In Ads Manager, comments cannot be replied to, removed or hidden when the ad was made only with an Instagram profile or Facebook Page `[M]`.

**What decision it drives.** If you want to moderate comments on Threads ads, use a real Instagram-associated Threads account, not a backed identity `[I]`.

**Common mistakes.** Assuming Threads can be bought alone; using a private or picture-less Instagram account; forgetting that the Advertiser role on the Page is needed for a Page-backed account.
Sources: F95–F101, F102–F121, F122–F128, F143–F154

#### Instagram accounts without a Facebook Page
An ad from an Instagram account that has no Facebook Page can run only in Instagram placements. If `instagram_positions` is not set, the ad runs in all available Instagram placements `[M]`. Meta's partnership ads API guides, by contrast, take the brand's Facebook Page ID as the ad identity, and a trade report citing a Meta white paper says a Page is needed for partnership ads; so the Instagram-only rule holds for ordinary ads, and partnership ads need a Page `[M]`.
Sources: F93, F94

#### Instagram search results video ads
Video ads for the Instagram search results grid began rolling out on 6 October 2026 (module table). Meta's error reference says that where the feature is not yet available to an account, ad creation returns error 100 subcode 5234001, and retrying does not change that `[M]`.
Sources: F21, F130

#### Video ads through the API
Publishing video ads through the API uses the Resumable (non-chunking) upload protocol, and the video is published by setting `upload_phase` to `finish` on the `video_ads` endpoint. The `since` and `until` filters on the video list accept `dd mmm yyyy`, `yyyy-mm-dd` or `dd-mmm-yyyy` `[M]`.
Sources: F131–F133

#### Media titles in a catalog
A **media title** is a catalog item that describes a film or show rather than a product. Items can be created through a product feed, the Items Batch API or the Product Catalog Media Titles edge `[M]`. The catalog edge cannot update items (use the media title node), and the feed edge cannot create feeds (use the Product Feed node). The `filter` parameter must be a JSON-encoded rule, for example `media_category` equal to `Movie` `[M]`. Catalog details belong to 07-catalog-commerce.
Sources: F89–F92

#### Where Meta ads are chosen, and brand controls
When creating an ad you choose the objective, the people to reach, placements and format; in Ads Manager you can edit audience, budget and placements across many ads and duplicate ads to copy them `[M]`. Brand suitability controls set on the account apply automatically to ads made in it, including with Advantage+ placements `[M]`. If you do not want to change an Instagram or Facebook name to keep running, Meta says you can remove Instagram from placements and run ads only on Facebook `[M]`. If an ad cannot run on some placements because the campaign limit is exceeded, the entries may be blocked at account or business level instead `[M]`.
Sources: F137–F142

- Whether Threads username matching is still required (Meta's help page says both).
- How fast Threads delivery will grow; Meta says only that volume is intentionally low for now.
- When Instagram-only Page-less accounts may run partnership ads: Meta's guides and a trade report point to a Page being needed, but no Meta page found says so directly.
- Meta states that full access to a business asset alone does not let you edit people's permissions; portfolio full access is needed [M] ([source](https://www.facebook.com/business/help/299504287548592)). Separately, one page says you can assign certain assets to people in the portfolio with asset full access.
- No page found gives the click path for removing a person from a portfolio. People who have not set up two-factor authentication are prompted to do so the next time they try to access the portfolio [M] ([source](https://www.facebook.com/business/help/280940009201586)).
- No number is published for how many ad accounts a new portfolio may create; only a practitioner blog states one.
- Which businesses can use system users is not stated beyond "not every business".
- The Instagram "Business Manager" identity is described only through the API pages; its Ads Manager equivalent is not stated.
- The Meta AI answer on the 3 August 2026 Pixel prompt is unverified.
- How long Activity history is kept, and which change types it records; the pages read give only the panel and the fields (who, what, when).
- Whether the recommendation-score history API returns the same score as the Opportunity score in Ads Manager.
- Rate-limit numbers for the Marketing API (general) and for the two MCP servers; only "per app and per user" is stated for the developer-tools server.
- What a Content List contains, and what the other list types are (the API handles only active manual lists).
- The per-country cap on Advantage+ Shopping Campaigns (error 2446867) and the limit on archived ad sets (error 1487990) are not given as numbers.
- A Meta page says that to authorise Instagram you open Page setup in the Page settings menu and select View next to Issue, electoral or political ads [M] ([source](https://www.facebook.com/business/help/1096686790667310)); whether the Instagram Authorise button is the same process as authorisation for political ads, and what each authorisation is for, is still not known.
- The Conversion Leads app hashes email, phone, name, date of birth, gender, city, state, zip code, country and external ID with SHA-256 inside Salesforce before sending them to Meta [M] ([source](https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/salesforce-app.md)).
- The `entity_id` is described three ways across the Business Agent pages (Business Manager ID, phone number ID, billable account ID). The pages disagree or apply to different endpoints; check each endpoint page.
- The allow-list limit: one test implies 20 consumer numbers per business phone number, but no page states it.
- Whether setup of Meta Business Agent is possible without code, and how many agent types exist beyond the four examples.
- The Product Extensions default: the pages do not define "product extensions".
- How many events pass through the Salesforce queue and how fast; "OBO" and "MCP" are not spelled out on the pages read.
- Entry limits for publisher block lists: Meta says limits exist but the page read gives no number.
- Whether "MBE" and "FBE" are the same product or two names: the commerce pages use both without a definition.
- Which of the two Ads Reporting versions an account sees: the help page describes both.
- No official page found sets a minimum event match quality for delivery; the 7 (and 6) figures come only from videos.
- Where the first authorisation tab applies beyond cryptocurrency ads; the page read covers that case only.
- The catalog field reference pages (activities, apps and software, media titles, professional services, articles) list field limits; they belong to the catalog module and are not summarised here.
- Whether ads without impressions are charged, and the starting spending limit of a new ad account (practitioner figure USD 25 to 50 only): not on Meta pages read.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [00-foundations](00-foundations.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said it was not confirmed that website counts depend on the Pixel. A platform page states that the Attract more website visitors goal uses the Meta pixel together with the Landing page views performance goal [M] ([source](https://www.facebook.com/business/help/2513967775738161)). Still not known: whether every website count depends on the Pixel.
- **Open question:** The module said the Help wording for Cost per unique click and the interface columns were not reconciled. A platform page defines Cost per unique click as the average cost per unique link click, and another defines Cost per unique click (all) as amount spent divided by unique clicks (all), both estimated from sampled data [M] ([source](https://www.facebook.com/business/help/1654277868148371), [source](https://en-gb.facebook.com/business/help/336724533157327)). Still not known: why the Help title and text differ.
- **Open question:** The module asked whether Meta's current default attribution setting for Results matches the Help wording quoted in 2.7.3. A platform page states that Results use 7-day click, 1-day view and 1-day engagement by default, and use the ad set's own setting if it differs [M] ([source](https://www.facebook.com/business/help/611432918970668)). Still not known: how this relates to the 2026 changes in 10-measurement, as the page is not dated in the facts.

## Check yourself

1. Your tool vendor says its integration stopped working with error 200, subcode 5258002. What state is the API access in, and how is it fixed?
   **Answer:** Access is deactivated. It is fixed by completing the Data Protection Assessment. Disrupted access (5258001) needs the Data Use Checkup, and reactivation after deactivation (5258003) needs developer registration.
2. You want to buy Threads ads only. Why will Ads Manager not let you?
   **Answer:** Threads feed cannot be bought alone. It must be chosen together with Instagram feed or Facebook feed.
3. A system user token that works elsewhere fails on the ads MCP server. What is one likely reason?
   **Answer:** Only system user tokens whose role is Employee work with the ads MCP server. Tokens from an Admin-role system user cannot access it.
4. You set an agent budget with no thought about it and leave the default audience. What risk do you run?
   **Answer:** With no budget configured, usage is unlimited, and the default audience is everyone, so the agent can spend without a ceiling.
5. A Meta Business Agent budget has `start_date` set but no `end_date`. What happens?
   **Answer:** The request is rejected. If you set `start_date` you must also set `end_date`, and the span must not be longer than the window.
6. Why might a Salesforce lead-feedback setup send no events and show no error?
   **Answer:** A Salesforce user with neither permission set produces no events and sees no error, and field-level permission failures also send nothing silently. Compare counts in Diagnostics against Salesforce to check.

## Connects to

- [00 — Foundations](00-foundations.md): the module this supplement updates
- [02 — Signals](02-signals-update.md): measurement and event setup around the account
- [07 — Catalog and commerce](07-catalog-commerce-update.md): catalogs, media titles and commerce integrations
- [08 — Leads and messaging](08-leads-messaging-update.md): WhatsApp pricing and lead handling for Meta Business Agent
- [13 — Policy and privacy](13-policy-privacy-update.md): disclaimers and authorisation for social issue, election and political ads
- [14 — Glossary](14-glossary.md): definitions of the new terms
