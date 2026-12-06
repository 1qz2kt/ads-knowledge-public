# 11 — Diagnostics: December 2026 update

Verified on: 2026-12-05 · Supplement to [11 — Diagnostics](11-diagnostics.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.3: two new object states, `IN_PROCESS` (the platform is still processing a create or edit request) and `WITH_ISSUES` (processing failed, with the error text in `issues_info`), are part of the delivery status list from API version 4.0. `[M]`
- Section 2.3: an object that is `IN_PROCESS` should be left alone and re-read, and one that is `WITH_ISSUES` needs its `issues_info` read before any edit. `[I]`
- Section 2.3: error 2061015 blocks publishing when no destination is chosen. Where the destination comes from depends on the conversion location, the ad format and the creative selections. `[M]`
- Section 2.3: Meta lists separate troubleshooting topics for ads stuck in publishing, ad editing issues (1860014), previews and incorrect rendering. Only the topic names were read, not the fix steps. `[M]`
- Section 2.9: an ad account that stays ineligible for reinstatement for six months can no longer be reinstated, and Meta may disable an account permanently before then. Only an ad account admin can request a review. `[M]`
- Section 2.13: duplicating an Advantage+ campaign keeps its Advantage+ settings turned on, and a duplicate of an ad with Placements with Advantage+ on also gets newer placements. `[M]`
- Section 2.13: copy and paste works only within one ad account and one browser window, so it is not a way to move ads between accounts. `[M]`
- New section 2.15: a catalog error report older than 30 days is no longer available (status `ERROR_REPORT_OUTDATED`), so download reports within that window. `[M]`
- New section 2.15: feed errors can be fixed with rules, with documented limits, and price must carry a currency code (write `10 USD`, not `$10`). `[M]`
- New section 2.16: a step-by-step check for Meta emails that never arrive, from your own notification settings to your organisation's mail filters. `[M]`
- New section 2.17: health and wellness rejections come down to a specific claim, image, targeting age or product type. Several weight loss, cosmetic and sexual health categories are allowed only to people aged 18 or older. `[M]`

### New terms

- [**in-process ad object**](14-glossary.md#in-process-ad-object): a campaign, ad set, ad or creative whose request has been received and which is still in the background post-processing phase (`effective_status` value `IN_PROCESS`). `[M]`
- [**with-issues ad object**](14-glossary.md#with-issues-ad-object): a campaign, ad set, ad or creative for which post-processing failed (`effective_status` value `WITH_ISSUES`, with the error in `issues_info`). `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026

The platform's pages do not give an effective date for most of the items below; the "Date" column says so where that is the case.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| Not stated (as of December 2026) | A catalog error report older than 30 days is no longer available; requesting it returns the status `ERROR_REPORT_OUTDATED`. Download reports within that window. | New 2.15 (catalog feed troubleshooting) | `[M]` |
| Not stated (as of December 2026) | Duplicating an Advantage+ campaign keeps its Advantage+ settings turned on. | 2.13 Launch and review routines | `[M]` |
| Not stated (as of December 2026) | An ad account that stays ineligible for reinstatement for six months can no longer be reinstated; the module only says unused prepaid services may be lost. Meta may also disable an account permanently before the six months end. | 2.9 Account-level causes | `[M]` |
| Not stated (as of December 2026) | New troubleshooting pages are available for ads stuck in publishing, "destination" error 2061015, and health and wellness policy rejections. | 2.3, 2.17 | `[M]` |
| From API v4.0 (documented as current in December 2026) | Two object states, in-process and with issues, describe the time between sending a create or edit request and the ad being usable. | 2.3, 2.13 | `[M]` |

Sources: F1, F3, F5, F9, F24, F25, F148

---

### 2.3 Not delivering or not spending
**Module section:** [11 — Diagnostics, section 2.3](11-diagnostics.md) · **What changed:** new feature (in-process and with-issues states), new rule (destination error), more evidence

The module's "Gate 1: can the ad run?" lists the statuses an ad can show and the "Update required" fixes. This update adds two states that appear while an ad is still being built, one error that blocks publishing, and a list of Meta's own troubleshooting topics.

#### In-process ad objects and with-issues ad objects
**What they are.** When you create or edit a campaign, ad set, ad or creative, the platform does not finish the work at once. It accepts the request and then carries out follow-up work in the background, called post-processing. An **[in-process ad object](14-glossary.md#in-process-ad-object)** is an object (campaign, ad set, ad or creative) whose request has been received and which is still in that post-processing phase. A **[with-issues ad object](14-glossary.md#with-issues-ad-object)** is an object for which post-processing failed. Both are named by the values `IN_PROCESS` and `WITH_ISSUES` of the field `effective_status`, which is the current delivery status of the object after processing. From version 4.0 of the Marketing API, `IN_PROCESS` stands for the post-processing phase after a request is received, and if post-processing fails the object becomes `WITH_ISSUES` and the error text appears in the field `issues_info` `[M]`.

**Why the system behaves this way.** Creating an ad touches several systems (review, delivery setup, creative rendering). Instead of making your request wait for all of them, the platform answers early and finishes later `[I]`. The consequence for diagnosis: an object that you just created or edited can legitimately show neither "active" nor "rejected" for a short time, and an object that never leaves the `WITH_ISSUES` state has an error that you must read and fix before it can deliver `[I]`.

**The full list of delivery statuses.** The allowed values of `effective_status` include `ACTIVE`, `PAUSED`, `DELETED`, `PENDING_REVIEW`, `DISAPPROVED`, `PREAPPROVED`, `PENDING_BILLING_INFO`, `CAMPAIGN_PAUSED`, `ARCHIVED`, `ADSET_PAUSED`, `WITH_ISSUES` and `IN_PROCESS` `[M]`. Before version 4.0, `effective_status` for campaigns and ad sets was the configured status or status, and for ads it was the pending-review value; the two new values are therefore what changed in v4.0 `[M]`. A separate field, `configured_status`, shows only whether the object is intended to be active; its allowed values are `ACTIVE`, `PAUSED`, `DELETED` and `ARCHIVED`, unchanged in v4.0 `[M]`. Read together: `configured_status` is what you asked for, `effective_status` is what the system is doing about it `[I]`. The field `status_name` gives the human-readable name of the status the object reached after processing `[M]`.

| Field | Answers the question | Values (as documented) |
|---|---|---|
| `configured_status` | Did I ask for this object to run? | ACTIVE, PAUSED, DELETED, ARCHIVED |
| `effective_status` | What state is it actually in? | The twelve values above, including IN_PROCESS and WITH_ISSUES |
| `issues_info` | Why did processing fail? | Error text, present when the status is WITH_ISSUES |
| `status_name` | What is the status in words? | Human-readable name |

**Getting notified instead of polling.** Developers can receive an event when an object finishes processing, through a webhook called `in_process_ad_objects` (and a matching one for objects with issues). The setup has these properties `[M]`:

1. Enabling the in-process webhook takes two API calls, and each call uses a different access token.
2. One call, "subscribed apps", uses an ad account admin token and connects one specific ad account to your app so that its events reach the app. It must be repeated for every ad account that should send events. The with-issues webhook has the same requirement.
3. When the subscription is created, your callback endpoint must send back the value of `hub.challenge`, or the subscription fails.
4. The event's `level` field says which kind of object it is about: `CAMPAIGN`, `AD_SET`, `AD` or `CREATIVE`.

**What to do when processing finishes.** An ad does not necessarily start by itself. After processing completes, you activate the ad by posting `status=ACTIVE` to the ad ID, and the parent ad set must also be activated with `status=ACTIVE` before delivery can begin `[M]`. This matches the module's point that a fixed ad set must be switched on again by hand: an ad set left paused makes its active ads silent `[I]`.

**Where it appears.** In the API and in webhook payloads. The pages read for this update describe the fields and events; they do not say how Ads Manager labels these states on screen (see the unknown list).

**Decision it drives.** If an object is `IN_PROCESS`, wait and re-read the status before changing anything. If it is `WITH_ISSUES`, read `issues_info` first; editing settings blindly can restart processing `[I]`. If it is `DISAPPROVED`, it is a review problem, not a processing problem, and the appeal path in 2.17 applies.

**Common mistakes.** Treating `IN_PROCESS` as a rejection; activating the ad but not its ad set; reading `configured_status` (what you intended) as proof that the ad can deliver; forgetting to repeat the subscription for each ad account.

Sources: F6–F8, F24, F25, F81–F89, F104, F105

#### Publishing blocked by a missing destination (error 2061015)
**What it is.** The destination is where a click or tap sends the person. Not choosing one can raise error 2061015 and block publishing; choosing a destination fixes it `[M]`.

**Why.** The destinations that are available depend on three things: the conversion location chosen at the ad set, the ad format, and the creative selections `[M]`. An ad cannot be built until it knows where it leads `[I]`. Where you pick it depends on the setup:

| Setup | Where the destination comes from |
|---|---|
| Sales objective, website as conversion location | Picked in the "Main destination" drop-down `[M]` |
| Engagement objective | You must choose a relevant call to action before the Destination option appears `[M]` |
| Carousel | Each card can have its own destination URL, set in Ad creative `[M]` |
| Collection ads | They normally open an Instant Experience, so no destination is chosen under Destination `[M]` |
| Message destinations as conversion location | No destination needs to be provided during ad creation `[M]` |

**Decision it drives.** If publishing fails with this error, check whether the conversion location, the call to action and the format leave the destination field empty or hidden; this is a setup error, not a delivery or policy one `[I]`.

**Common mistakes.** Looking for a destination field in a collection or messages setup where none is expected; choosing a conversion location, then changing the format and not re-checking the destination.

Sources: F9–F11, F106–F109

#### Meta's troubleshooting topics for publishing and rendering
The platform's Ads Manager troubleshooting page lists separate topics for these problems `[M]`:

- An ad stuck in publishing.
- Ad editing issues (error code 1860014).
- Ad preview issues.
- Ads that render incorrectly.
- Disabled or restricted accounts (see 2.9).

The pages read for this update name the topics; the individual fix steps were not part of the facts read. They are therefore listed here as places to look, not as procedures `[M]`.

#### Reading delivery-blocking errors with the Ads MCP tools
Meta's Ads connector for AI assistants (the "Ads MCP server") offers two help tools `[M]`. `ads_get_errors` returns the errors that block delivery for campaigns, ad sets, ads or an ad account. `ads_get_help_article` searches the Meta Business Help Center for articles on advertising concepts, policies or troubleshooting. They give you in one place what the module has you collect from three status levels (step 1 and step 4 of its fixed order) `[I]`.

Sources: F12–F15, F66, F67

## Practitioner evidence on these changes

No practitioner evidence was found.

## Field hypotheses (untested)

#### Not delivering or not spending (creator videos and AI answers)
These are claims to test, not advice. The module's own order of checks (status, dates, account, errors, then settings) is the reference.

**Creator videos `[S]`**

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Facebook Ads Not Spending? 5 Reasons", December 2026 or earlier | A cost cap or bid cap set too low stops spending; raising a tight cap or switching back to the default highest-volume setting restores it | Raise the cap in one grouped edit and compare spend over a full day | Agrees with the module's statement that a bid cap or cost goal may need to rise; the "default settings" advice has no Meta page |
| Same video | Broadening to a broad audience fixes non-spending; spreading a small budget over many ads stops effective spending; failed payment, reached account spending limit or an untrusted new account cause zero spend | Check payment and limit first (no test needed), then merge ad sets | Payment and limit agree with the module (gates 2); budget spreading and "untrusted new account" have no Meta page |
| Same video | Ads do not spend while the Delivery column shows in review or rejected | Read the Delivery column | Agrees with the module's gate 1 |
| Video "How to fix the Facebook Ads not delivering problem (step by step 2026)" | Delivery column shows the exact status; unpaid balances or declined payment methods halt delivery; ads in review are delayed until approved | Read the Delivery column; check Billing and payments | Agrees with the module (status table, payment failure) |
| Same video | Adding locations, age ranges, interests or behaviours restores delivery; very low daily budgets or aggressive manual bids keep ads out of auctions; a small budget rise or automatic bidding restores it quickly | One change at a time, holding creative fixed, for a few days | Partly supported: Meta's targeting fixes and "bid may need to rise" are in the module; "aggressive manual bid" and "small budget rise restores delivery" have no Meta page |
| Same video | Repeated edits to targeting, budget or creative reset the learning phase and slow delivery; leaving the campaign alone for several hours fixes learning-phase delays | Log edits; compare delivery after a no-edit period | Agrees with the learning rule (significant edit restarts learning); "several hours" is not a Meta number |
| Same video | A broken Meta Pixel or missing conversion event setup confuses optimisation and cuts delivery; verify firing in Events Manager | Events Manager test events | Partly agrees; the module's measurement checks apply |
| Video "How to Fix Zero Impressions or No Delivery" | Advertisers with zero impressions, no delivery or under-delivery can submit Meta's support form with the ad account and issue | Submit the form; record the answer time | The form is described by the video only; the Meta page was not read |
| Video "How to Use Click to WhatsApp Ads" | Published click-to-WhatsApp campaigns need enough balance in the Meta Ads wallet | Check the wallet balance | Partly agrees with the payment rules in the module |
| Video "How to connect app to Meta ad account in 2026" | A small test campaign after linking app assets prevents delivery errors | Run a small test after linking | No Meta page |
| Video "Meta Ads Aggregated Event Measurement" | Optimising for an event that is not prioritised can stop delivery to iOS 14.5+ users who opted out of tracking; frequent changes to event priority hurt delivery | Compare delivery by operating system before and after | First claim is not in the module; second partly agrees with Meta's priority guidance (see module 02) |

Sources: F16, F17, F156–F169, F170–F174

**AI-assistant answers `[A]`**

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer | "Preparing" means the ad passed review and is being matched to a bid and audience; after at least 1 impression it enters learning or becomes active | Watch status after a launch | Cited to a Help Centre article, not read directly |
| Meta AI answer | Learning limited means the ad set is unlikely to get about 50 optimisation events in the week after its last significant edit; low bids or cost controls can cause it; a tooltip on hover shows when; it is not a penalty and the ad set returns to Active once enough events arrive | Hover over the status; check events per week | Agrees with the module's "about 50 results" rule; the tooltip and "not a penalty" are new and unverified |
| Meta AI answer | A real decline would show clicks, views and conversions falling together | Check all three in the same week | Meta AI's own heuristic; no Help Centre source |

Sources: F150–F155

---

### 2.9 Account-level causes
**Module section:** [11 — Diagnostics, section 2.9](11-diagnostics.md) · **What changed:** new rule (reinstatement ends after six months), more detail

The module says a restricted account is handled in Business Support Home and that, after six months of ineligibility, unused prepaid services may be forfeited. The platform's help pages add the following.

#### Why an account is restricted and who can respond
Meta can restrict an ad account for policy violations, suspicious activity or incomplete verification `[M]`. The module lists the possible steps (confirm identity, complete verification, secure the account, request a review); the newly read pages add that only an admin of the ad account can request a review `[M]`, and that the steps for a given account are listed under "What you can do" in Account overview `[M]`. If you do not know who is an admin, find that out before the clock in the next section matters `[I]`.

#### The six-month limit, as now documented
**What the module says:** an account disabled for a policy violation that stays ineligible for reinstatement for six months may lose unused prepaid services where the law allows. **What is now stated:** after six months of ineligibility for reinstatement, the account cannot be reinstated at all `[M]`. The prepaid-services loss is the consequence the module already has. Separately, in some circumstances Meta may permanently disable an account before the six months end `[M]`. The pages read give no list of those circumstances.

**What the reader should do differently.** Treat six months as a hard upper bound: finish any identity, verification or review step well before it, and move unused prepaid balances or services into use if the account is at risk `[I]`. Do not assume the full six months are always available.

Sources: F4, F5, F18–F20, F146–F148

#### Account-level causes (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Click-to-WhatsApp Ads Tutorial: The Ultimate Agency Lead Gen Strategy" `[S]` | If the WhatsApp Business account is not connected to the Facebook Page, ads show an error saying the account is not connected | Connect the accounts, then re-open the ad | Partly supported; no Meta page read confirms the exact message |
| Video "Meta's Special Ad Category? What Insurance Agents Need to Know" `[S]` | Non-compliance with Special Ad Category rules risks a ban at ad account and advertiser level, including IP level; trying to bypass the requirements risks permanent suspension | Not testable without risking the account | No Meta page read says "IP level"; Meta's pages say only that accounts can be restricted or disabled |
| Video "Meta Insurance Special Ad Category" `[S]` | Running non-compliant ads risks a permanent ban at identity and IP-address level | Same | Partly supported (permanent disabling is documented, the IP detail is not) |

Sources: F21, F22, F176, F177

---

### 2.13 Launch and review routines
**Module section:** [11 — Diagnostics, section 2.13](11-diagnostics.md) · **What changed:** new feature (duplication and post-processing detail)

The module's routine tells you to prepare ads early and keep a decision log. Duplication is one of the common launch actions, and the platform's pages now describe how it behaves; the module only notes that duplicating an ad set removes detailed-targeting exclusions and that older Help text about dynamic creative is stale.

#### Duplicating campaigns, ad sets and ads
**How it works.** In the Campaigns table you can duplicate several campaigns, ad sets or ads at once. For an ad set or ad you choose the destination: the original campaign, an existing campaign or a new one; you also choose how many copies to make `[M]`. A tick box carries existing reactions, comments and shares over to the new ads `[M]`. If a campaign is eligible, you can instead apply chosen recommendations or duplicate it with your current setup `[M]`.

**What is copied, and what is not.**

| Case | Behaviour |
|---|---|
| Advantage+ campaign | Duplicated with the Advantage+ settings turned on (a change recorded in section 0) `[M]` |
| Ad with Placements with Advantage+ on | The duplicate also gets placements that became available after the original was created `[M]` |
| Creative customised for specific placements | Engagement can be carried to a duplicate only once `[M]` |
| Ad set that was deleted | Duplicating it creates a new ad set with the same settings that you can edit `[M]` |
| Ad originally generated with dynamic creative | Can be duplicated `[M]` |
| Ad not originally generated with dynamic creative | Dynamic creative cannot be applied to its duplicate `[M]` |
| Error 1487056 | The ad set may have been deleted, so only its name can be edited `[M]` |

The module already says that detailed-targeting exclusions are removed on duplication, except account-level ones. Two effects follow from the table: a duplicate of an ad with Placements with Advantage+ on is not an exact copy of the original's delivery surface, so comparing the two mixes a placement change with whatever you meant to test `[I]`; and engagement carried over once means a second-generation copy starts without the social proof `[I]`.

#### Copy and paste is a different tool
Copy-and-paste works for one ad account, in one browser window, at a time. Copied ads cannot be pasted across ad accounts or across several browser windows, and the copied items are cleared when you refresh the Ads Manager tab, switch ad accounts or copy a new selection `[M]`. For a move between accounts, duplication is therefore not the answer `[I]`.

#### After you create or edit through the API
Post-processing (see 2.3) belongs in the routine: after sending a request, wait until the object leaves `IN_PROCESS`, check `issues_info` if it becomes `WITH_ISSUES`, and only then activate the ad and its ad set `[M]`. A budget change after creation is a POST request to the ad account's adsets endpoint with the new budget parameters `[M]`.

Every ad is reviewed against the Advertising Standards before it runs on Facebook or Instagram `[M]`, which is why a new duplicate shows "In review" like any other ad `[I]`.

**Decision it drives.** Log, for every duplicate, whether the placements and engagement differ from the original, so a performance difference is not blamed on the wrong change.

**Common mistakes.** Pasting between accounts; assuming dynamic creative can be switched on for a copy of an older ad; treating a duplicate as identical to its original.

Sources: F3, F23–F30, F110–F119

---

### 2.15 Catalogue data feed troubleshooting (new)
**Module section:** new section, not in [11 — Diagnostics](11-diagnostics.md); background in [07 — Catalog and commerce](07-catalog-commerce.md) · **What changed:** new feature

A **catalog data feed** is the file or connection that lists your products for catalog ads. When a feed upload fails or items are rejected, catalog ads can stop or show fewer products. This section covers where to read the errors, the common causes and the fixes `[I]`.

#### Where to find upload errors
Upload errors and warnings can be checked in the Diagnostics section of Commerce Manager or through the Feed API, and should be checked after each upload session `[M]`. Severity matters: a **fatal** error means Meta cannot ingest the item; a **warning** means some recommended attributes are missing or malformed `[M]`.

#### The full error report through the API
The Data Feed Upload Error Report API can request a full error report for any feed upload session. To download the full list for Commerce, you must first query the most recent upload session `[M]`. The steps and statuses:

1. Query the latest upload session and keep its `UPLOAD_SESSION_ID`; give it to a Meta representative if you need help with an upload `[M]`.
2. Request the error report. If it is not ready, repeat the last call after a few seconds `[M]`.
3. When `report_status` is `WRITE_FINISHED`, the field `file_handle` holds a CDN (content delivery network) address from which you download the report `[M]`.
4. If the status is `FATAL_ERROR`, Meta failed to prepare the report; request it again to retry `[M]`.
5. If the status is `ERROR_REPORT_OUTDATED`, the session is older than 30 days and its report is no longer available `[M]`.

Because reports expire, download and store them each time rather than relying on being able to fetch them later `[I]`.

#### Fixing errors with rules
Meta offers suggested rules that can fix errors in a data feed. A rule is applied by associating it with the feed through an HTTP POST call `[M]`. Limits and behaviours documented `[M]`:

| Rule type or behaviour | Limit or condition |
|---|---|
| Letter Case Rule | The `type` parameter must be `capitalize_first`, `capitalize_all`, `to_upper` or `to_lower` |
| Value Mapping Rule | At most 10 mappings; string length of 20 |
| Updating a rule | Parameters can be updated; changing the attribute or the rule type means deleting and re-creating the rule |
| Batch API | Rules cannot currently be used with it |
| Error "Cannot access an object not managed by the business owning this app" | The app must belong to your business |

#### Data rules that cause errors
Products need a price to run in ads, and a price must carry a cost and an ISO currency code: write `10 USD`, not `$10` `[M]`. Accepted GTIN (global trade item number) types are UPC, EAN, JAN and ISBN `[M]`.

#### Product reviews feed
Product review data is a separate feed. Its file must be CSV, follow the Product Review Feed Schema, and be under 100 MB `[M]`. You create the feed by posting to the `product_feed` edge with `feed_type` `PRODUCT_RATINGS_AND_REVIEWS` for the catalog, then upload the file with a POST request to the feed's uploads edge `[M]`.

#### Ad-creation errors that name their own help topics
Meta's Ads Manager troubleshooting page has a separate topic for each of these messages `[M]`:

| Error message | Code |
|---|---|
| "Something went wrong" | 1487470 |
| "The ad is not available" | 2446289 |
| Unsupported ad type or removed post | not stated |
| Ad processing error | several codes |
| "Facebook Page is missing" | 1443121 |
| "Pages don't match" | 1885029 |
| No promotion object found | 1815430 and 1487790 |
| Call-to-action buttons on ads from an existing post | 1815563 and 2446433 |
| Display formats error | 1815952 |
| Link failures | 2490193 |

The fix steps for each were not part of the facts read; use the code to find the topic `[M]`.

**Decision it drives.** Fatal errors first (they remove items), then price and currency format, then warnings. Re-check Diagnostics after each upload `[I]`.

**Common mistakes.** Writing prices with a symbol only; fetching an error report after 30 days; trying to apply rules to a Batch API feed.

Sources: F31–F51, F68–F80

---

### 2.16 Email deliverability for lead notifications (new)
**Module section:** new section, not in [11 — Diagnostics](11-diagnostics.md) · **What changed:** new feature

Some Meta emails (for example the one that authorises a setting or sends lead notifications) never arrive. The platform's help page gives the checks, and the order is from your own settings outward `[I]`.

1. Email notifications must be turned on, or the authorisation email will not arrive `[M]`.
2. Confirm that the address used for notifications and updates is the one you intend `[M]`.
3. If the email has not arrived after one hour, work through the remaining checks `[M]`.
4. Check the spam or junk folder `[M]`. Even when the mail host accepts the sender, clients such as Outlook may still mark the email as spam or junk `[M]`.
5. If you use an organisation's mail host, the email administrator must add `facebookmail.com` as a safe sender, and must enable Meta's listed origin server IP addresses so that the organisation does not reject mail from that domain `[M]`. Administrators are encouraged to set the safe sender centrally for everyone `[M]`.
6. With Microsoft Exchange, `facebookmail.com` can be enabled using the `Set-MailboxJunkEmailConfiguration` cmdlet; to stop mail being lost in Outlook Clutter, Exchange Online administrators can create two transport rules with the Exchange Online PowerShell cmdlet `[M]`.

**Why this order.** Steps 1 and 2 are things only you can have set; steps 4 to 6 involve your mail provider, which may be controlled by someone else, so asking for help comes last `[I]`.

**Decision it drives.** Whether to change a Meta setting or ask your own IT administrator.

**Common mistakes.** Waiting longer than an hour before checking; asking Meta about a missing email that a mail filter dropped.

Sources: F52, F53, F120–F127

#### Email and delivery support (creator video)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "How to Fix Zero Impressions or No Delivery in Your Meta Ads" `[S]` | Completing Meta's troubleshooting support form connects advertisers directly with support staff about delivery problems | Submit the form and record the reply | The help pages read do not describe this form |

Sources: F54

---

### 2.17 Health and wellness policy rejections (new)
**Module section:** new section, not in [11 — Diagnostics](11-diagnostics.md); policy background in [13 — Policy and privacy](13-policy-privacy.md) · **What changed:** new rule

When an ad is rejected under health and wellness, the cause is a specific claim, image, targeting age or product type in Meta's health and wellness policy `[I]`. All items below come from that policy page `[M]`.

#### What is not allowed in any health ad
- Claims the policy prohibits.
- Clickbait tactics in health, weight loss and weight gain ads.
- Specific outcomes promised within a set timeframe, unless disclaimers or qualifiers are included. Dietary weight ads may include a clear indication of the time it takes to reach noticeable results.
- Ads claiming to cure, heal or eliminate listed incurable diseases or terminal illnesses, even when made by health professionals. The list includes diabetes, herpes, thyroid, psoriasis, Ebola, cancer, autism, Alzheimer's, Parkinson's, amyotrophic lateral sclerosis (ALS) and HIV. The ban does not cover claims about treating or managing symptoms of those conditions.
- Skin whitening or bleaching products that cause permanent skin colour change.

#### Weight loss, weight gain and cosmetic ads
Not allowed: a close-up of a body area with pinched fat; a claim that results come solely from wearable products; statements of inferiority about physical appearance (weight loss, weight gain or cosmetic ads).

Allowed only when the audience is aged 18 or older:

| Category | Examples named |
|---|---|
| Dietary weight loss or weight gain supplements or pills | Promotion allowed to those 18 and older |
| General cosmetic ads with before-and-after transformations | Allowed to those 18 and older |
| Cosmetic procedures | Breast augmentation, rhinoplasty |
| Skin and hair treatments | Hair restoration, dermal fillers, skin rejuvenation, injectable treatments, chemical peels |
| Device-based treatments | Micro-needling, non-ablative laser, laser or light treatments, micropigmentation |

#### Sexual and reproductive health
- Not allowed: promoting the sale or use of adult sexual arousal products or services; products focused on sexual pleasure or enhancement (for example sex toys); adult sexual services (strip clubs, cabarets, adult cinemas); genital procedures focused on sexual pleasure (for example G-spot augmentation).
- Allowed to people aged 18 or older only if the focus is health and medical efficacy, not pleasure: sexual and reproductive health or wellness products.
- Reproductive genital surgeries may be promoted only for their medical benefits; the list is male circumcision, vaginoplasty, vasectomy and gender reassignment surgeries.
- Family planning items for those 18 and older include IVF and other artificial insemination procedures.

#### If your ad was rejected
You can request a review of an ad you believe was rejected incorrectly in Business Support Home `[M]`, and a disapproved ad can be appealed if you believe the disapproval was incorrect `[M]`. Compare the ad's text, image and age targeting against the lists above first; appealing before fixing a real violation wastes the appeal `[I]`.

**Decision it drives.** For a rejected ad, decide whether it is a claim problem (change the copy or image), an audience problem (set minimum age to 18) or a product problem (not promotable).

**Common mistakes.** Using a before-and-after image in a weight loss ad (not allowed) versus a general cosmetic ad (allowed to 18+); writing "cures cancer" when "helps manage symptoms" may be allowed.

Sources: F55–F63, F103, F128–F145

#### Health and special-category rejections (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "HOW TO FIX THE FACEBOOK ADS NOT DELIVERING PROBLEM" `[S]` | Ads recently rejected, limited or flagged see significantly reduced delivery | Compare delivery on a new ad after one was rejected | Partly supported; no Meta page read gives a delivery penalty |
| Video "Meta Ads Special Ad Categories" `[S]` | Not declaring a Special Ad Category when copy, creative or landing page cover regulated topics causes rejection | Declare the category and republish | Agrees with Meta's category requirements (module 13) |
| Video "Meta's Special Ad Category? What Insurance Agents Need to Know" `[S]` | Zip code fields in lead forms under a Special Ad Category cause rejection | Remove the field and resubmit | No Meta page read; related restrictions in module 13 |

Sources: F64, F65, F175

## What is still not known

- How Ads Manager labels in-process and with-issues states on screen, how long post-processing normally takes, and which errors appear in `issues_info`: the pages read describe API fields only.
- Fix steps for each Ads Manager troubleshooting topic (stuck in publishing, editing issues 1860014, preview, rendering, and the error codes listed in 2.15): only the topic names were read.
- The circumstances in which Meta permanently disables an account before six months, and the effective date of the six-month reinstatement rule.
- Effective dates for the Advantage+ duplication behaviour and the 30-day error-report expiry.
- Whether the learning-limited tooltip and "Preparing" definition given by Meta AI match the live Ads Manager (cited only through an AI answer).
- Whether the `[S]` claims that a Special Ad Category ban reaches IP level, or that ads lose delivery after a rejection, are true: no Meta page read says so.

## Check yourself

1. An ad you just created through the API shows the status `IN_PROCESS`. Is it rejected, and what should you do?
   **Answer:** No. `IN_PROCESS` means the request was received and post-processing is still running. Wait and re-read the status before changing anything. If it becomes `WITH_ISSUES`, read `issues_info` first.
2. After processing finishes, what must you activate for an API-created ad to start delivering?
   **Answer:** Both the ad (post `status=ACTIVE` to the ad ID) and its parent ad set (`status=ACTIVE`). An ad set left paused keeps its active ads silent.
3. Publishing fails with error 2061015. What is the likely cause?
   **Answer:** No destination was chosen. The available destinations depend on the conversion location, the ad format and the creative selections, and some setups (collection ads, message destinations) are not expected to show a destination field.
4. An ad account has been ineligible for reinstatement for six months. What is the position now?
   **Answer:** It can no longer be reinstated, and the loss of unused prepaid services that the module mentions is a consequence. Meta may also disable an account permanently before the six months end, so finish any review step well before then.
5. Why is duplicating an ad with Placements with Advantage+ on not an exact copy for testing?
   **Answer:** The duplicate also gets placements that became available after the original was created, so comparing the two mixes a placement change with whatever you meant to test.
6. You need a full catalog error report for an upload from 45 days ago. Can you get it?
   **Answer:** No. Reports for sessions older than 30 days return `ERROR_REPORT_OUTDATED` and are not available, so download and store each report when you need it.

## Connects to

- [11 — Diagnostics](11-diagnostics.md): the module this supplement updates
- [07 — Catalog and commerce](07-catalog-commerce.md): background for the catalog data feed troubleshooting in 2.15
- [13 — Policy and privacy](13-policy-privacy.md): policy background for the health and wellness rejections in 2.17
