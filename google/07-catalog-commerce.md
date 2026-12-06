# 07 — Catalog and commerce

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (15 statements that said something was not known corrected from platform pages)

**Where this sits:** This module covers the product side of Google advertising. Earlier modules explain how the system and the campaign types work; this one explains how a shop's catalogue gets into Google and turns into Shopping, Performance Max and remarketing ads. It feeds the measurement and diagnostics modules with product-level data.
**Read first:** [01 — System model](01-system-model.md), [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Set up Merchant Center, link it to Google Ads and keep the link and the data healthy.
- Write product data that follows the rules for identifiers, titles, images, price, availability and shipping.
- Read product diagnostics, find why a product is not serving and fix it.
- Organise products into product groups and run Shopping and Performance Max for retail.
- Use promotions, ratings, dynamic remarketing and tracking templates, and recognise where Demand Gen, video, app and vehicle ads use the feed.

## 1. The idea in plain words

Imagine you own an online shoe shop with 400 products. You cannot write 400 ads by hand, and you do not want to. So you do something different: you hand Google a catalogue. Each product gets one row with its name, picture, price, whether it is in stock, what it costs to ship and a link to the page where it can be bought. That catalogue lives in an account called Merchant Center. Google reads it and builds the ads for you, choosing which product to show to which shopper.

Before anything can show, two things have to be true. The catalogue has to be in Merchant Center, and Merchant Center has to be linked to your Google Ads account, because that is where you spend money. Without the link, the campaign has nothing to sell.

Then the catalogue has to be good. Google checks every row against your website. If the price in the catalogue is not the price on the page, or the barcode number is wrong, or the picture carries a watermark, the product is held back. Google also expects the catalogue to be refreshed regularly, and an old one stops working.

When products are flowing, you decide how to bid. You can group products (all running shoes, all clearance items) and set a bid for each group. Or you can let Performance Max, an automated campaign type, spread your budget across Google's surfaces using the same catalogue. Either way, the products in the catalogue are the only things you can advertise.

Around this core sit extras: sale labels and offers, star ratings from reviews, ads that follow a visitor around with the exact items they looked at, tracking links that tell you where clicks came from, and local versions that show what is in stock at a nearby store. Car dealers have a special variant with its own catalogue fields.

Why should a beginner care? Because most Shopping problems are not bidding problems. They are catalogue problems: a missing field, a mismatched price, a feed that went stale. If you learn to read the catalogue like Google does, you can fix the cause instead of guessing.

### Key terms used in this module

- [**Merchant Center**](14-glossary.md#merchant-center): the account where a business stores its product catalogue for Google. Product data needs a feed set up in a Merchant Center account, and retail businesses need one to create product feeds. [M]
- [**product feed**](14-glossary.md#product-feed): the file or automated submission with one entry per product that carries product data into Merchant Center. Shopping ads decide where to show from this data, not from keywords. [M]
- [**product data**](14-glossary.md#product-data): the information inside the feed, described product by product through named fields called attributes. [M]
- [**GTIN**](14-glossary.md#gtin): the Global Trade Item Number printed under a barcode, the same worldwide for one product, so Google can recognise that two shops sell the same item. It must pass GS1 validation; an incorrect one gets the product disapproved. [M]
- [**MPN**](14-glossary.md#mpn): the manufacturer part number, the code the maker gives a product. It is required only when the product has no manufacturer-assigned GTIN. [M]
- [**item group ID**](14-glossary.md#item-group-id): the shared label (`item_group_id`) that tells Google several rows are variants of one product, such as sizes and colours of one shirt. [M]
- [**supplemental feed**](14-glossary.md#supplemental-feed): an extra feed that adds or overrides attributes for products already in the main feed, without resending the whole catalogue. The only use the help pages detail is cost of goods sold. [I]
- [**Google product category**](14-glossary.md#google-product-category): the single most relevant category from Google's fixed list, given as a path or preferably a numerical ID. [M]
- [**product type**](14-glossary.md#product-type): your own category path for a product, up to 750 characters. Only the first value is used for bidding and reporting in Shopping campaigns. [M]
- [**product group**](14-glossary.md#product-group): a set of products from Merchant Center data that you bid on together, defined by attributes such as brand, category, item ID or custom label. A product must belong to one to show in Shopping ads. [M]
- [**Shopping ad**](14-glossary.md#shopping-ad): an ad built from one product's data (image, title, price, store) rather than text you write. It needs product data in Merchant Center and a Shopping or Performance Max campaign. [M]
- [**Performance Max**](14-glossary.md#performance-max): a campaign type where you give a goal, a budget and assets, and Google's automation picks where each ad runs and what to bid. With a feed attached it can serve Shopping ads. [M]
- [**target ROAS**](14-glossary.md#target-roas): the return on ad spend you ask bidding to reach. A 400% target asks for about $4.00 of conversion value per $1.00 spent. [M] [I]
- [**local inventory ad**](14-glossary.md#local-inventory-ad): a Shopping ad telling a shopper near a store that the product is in stock there. It needs a product record plus store-level inventory sent regularly. [M]
- [**promotion**](14-glossary.md#promotion): an offer such as a discount, free gift or free shipping attached to products so it shows on Shopping ads. Not the same as promotion assets or Google Ads ad credit. [M]
- [**product rating**](14-glossary.md#product-rating): the average star score (5-star scale) shown with the number of reviews. A product shows a rating only with at least 3 reviews. [M]
- [**dynamic remarketing**](14-glossary.md#dynamic-remarketing): remarketing where the ad is assembled from a product catalogue so each visitor sees the items they looked at. It works with Display, Performance Max and App campaigns only. [M]
- [**tracking template**](14-glossary.md#tracking-template): a URL pattern set in Google Ads that wraps the landing page address with extra parameters or a redirect. It must include a parameter that inserts the final URL. [M]
- [**ValueTrack**](14-glossary.md#valuetrack): placeholders in curly brackets, such as `{lpurl}`, that Google replaces with real values when the ad is clicked. [I]
- [**Vehicle ads**](14-glossary.md#vehicle-ads): ads showing individual cars from a dealer's or manufacturer's inventory, built from a feed with car-specific fields. Several parts are still in beta. [M]
- [**VIN**](14-glossary.md#vin): the vehicle identification number, 17 characters and unique per vehicle; optional in some countries. [M]

## 2. Mechanics

### 2.1 Merchant Center and linking

#### What Merchant Center is and why product ads need it
A shop that wants its products to appear in Google's shopping ads cannot simply point Google at its website. Google needs the products as structured data: one row per product, with a price, a picture, a link and so on. [**Merchant Center**](14-glossary.md#merchant-center) is Google's account system where a business keeps that data. The business uploads a [**product feed**](14-glossary.md#product-feed) (a file or automated submission with one entry per product) into Merchant Center. The information inside the feed is called [**product data**](14-glossary.md#product-data). The help pages state the requirement directly: product data needs a feed with all product information, set up in a Merchant Center account [M]. Retail businesses need a Merchant Center account to create product feeds [M].

Using product data in campaigns therefore takes two steps: build a feed in Merchant Center, then link that account to the Google Ads account [M]. The link matters because the ad campaigns are created in Google Ads (or, for Performance Max, in Merchant Center) while the product facts live in Merchant Center. Without the link, the campaign has nothing to read. The help pages say this several ways:
- A Merchant Center account with uploaded product inventory is required before a Shopping campaign can be created [M].
- A Shopping campaign needs a Merchant Center account linked to the Google Ads account [M].
- Shopping and Performance Max campaigns that use a Merchant Center feed need both accounts, linked together [M].
- Shopping ads must also be enabled in the Merchant Center account [M].
- If the two accounts are not linked, products are not eligible to serve in Shopping campaigns [M].

The same link also feeds dynamic remarketing, which lets a campaign show people products they already looked at: linking lets those campaigns use the product data submitted to Merchant Center [M].

Sources: F2, F3, F199, F200, F204, F222, F227, F235, F239, F243

#### Creating the account
Several rules are fixed at creation, so decide them before you start.

| Setting | Rule |
|---|---|
| Sign-up Google account | One Google Account email address can create only one Merchant Center account [M]. The account used to sign up must have admin access to it [M]. |
| Business country | Chosen during setup; cannot be changed later [M]. |
| Time zone | Set automatically from the country or region chosen under Business address [M]. |
| Sub-account country | A sub-account with no country in its business information takes the country of its aggregator Merchant Center account [M]. (An aggregator account is a parent account that holds sub-accounts; the help pages use the term without defining it further.) |
| Accounts per user | One user can be added to at most 100 Merchant Center accounts [M]. |
| Supported countries | Listed in the help article "Use the right language and currency" [M]. |

If you create a new Google Ads account through Merchant Center, the time zone and currency you choose there cannot be changed after the account is created [M]. This matters because campaign budgets and reports are in that currency and day boundaries follow that time zone.

If you use several Google products for the business, Google advises using the same Google Account login for all of them [M]. This avoids accounts that cannot see each other later.

When a store runs on a third-party platform, linking that platform (Shopify is the example) syncs its products into Merchant Center automatically [M]. Section "Keeping data current" below explains which side wins if the two disagree.

Sources: F25, F26, F27, F28, F29, F30, F31, F46, F185, F231

#### Linking Merchant Center to Google Ads
A link is a two-sided agreement: one account asks, the other approves. Either side can start it.

**Starting the link from Merchant Center**
1. In Merchant Center, open the three-dot menu and choose Account linking [M].
2. Enter the Google Ads customer ID of the account to link [M]. If you do not manage that account, you need its customer ID, shown at the top of any Google Ads page near the account email address [M].
3. Sign in to Google Ads and approve the request there [M]. The request must be approved inside the Google Ads account being linked [M].

**Starting the link from Google Ads.** A pending request from Google Ads shows in the Google Ads tab of Apps and services in Merchant Center, with its customer ID [M].

**Who can do what**
- Only a Merchant Center admin can start a linking request [M].
- Only a Google Ads admin can approve a request in Google Ads [M].
- Admin access to the Merchant Center account is required to accept a request that came from Google Ads [M].
- If the same person is an admin of both accounts, the link is approved automatically [M].
- A request can be canceled or resent at any time [M].

**Conditions before linking**
- Both accounts must have no account-level policy violations [M].
- If 2-Step Verification (a second sign-in check, such as a phone prompt) is required for the Google Ads account, it must be enabled, or the requirement turned off in Google Ads, before linking [M]. Google recommends turning it on to secure a Google Ads account [M].
- A Google Ads manager account (MCC, My Client Center, the account type that supervises other accounts) cannot be linked to Merchant Center [M]. Link the individual accounts it manages instead.

**Limits**

| Limit | Value |
|---|---|
| Google Ads accounts linked to one Merchant Center account | up to 500 [M]; multiple Google Ads accounts can be added to one Merchant Center account [M] |
| Merchant Center accounts per campaign | one at a time [M] |
| Changing the linked account after a Shopping campaign is created | not possible [M] |
| Google Ads accounts linked to one Business Manager | up to 20 [M] |

The help pages mention a "Business Manager" and a "Link to Merchant Center only" option, which links the Google Ads account to Merchant Center without linking to Business Manager [M]. No platform page found defines Business Manager further.

Two timing points. No waiting period applies after linking, but products can take time to appear [M]. Advertisers who already use Merchant Center but are new to Google Ads are advised to create their first campaign in Merchant Center [M]. Performance Max campaigns are created and monitored in Merchant Center, while bidding options are edited in Google Ads [M]. A Google Ads account must be created or linked, and billing set up in Merchant Center, before managing Performance Max there [M]; payment information is requested during setup if billing is not yet set up [M].

Sources: F3, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F47, F48, F49, F50, F51, F7, F9, F65, F66, F69, F95, F96, F211, F226, F228, F229, F230

#### Roles and permissions
Linking two accounts does not give a person access to both. Each person needs rights in each account.
- Merchant Center users need admin or standard access to the linked Google Ads account to create or edit campaigns [M].
- A Google Ads admin who has no access to the linked Merchant Center account cannot edit or add products or create Merchant Center campaigns [M].
- Removing a link: after an accepted link, either side can remove it at any time [M]. A Google Ads admin or a Merchant Center admin can do it [M]. A Google Ads account linked to Business Manager can be unlinked only by a super admin [M].
- To unlink in Merchant Center, open Apps and services and choose Remove access for that account [M]. To unlink in Google Ads, open Data manager, choose Details under Google Merchant Center, then Unlink [M].
- Ownership of Google Ads, Google Analytics and Merchant Center can be transferred to another Google Account [M]. The email entered must match that person's Google Account email [M]. Some Merchant Center transfers may require contacting Merchant Center user support [M].

Sources: F7, F8, F10, F11, F52, F53, F54, F55, F215, F216, F218

#### What linking shares and what unlinking breaks
Linking shares the Merchant Center account name and ID with Google Ads [M], plus the product titles, descriptions and images shown on Google Search and Maps [M]. In the other direction, clicks and conversions from Google Ads campaigns, ads and ad groups flow to Merchant Center [M].

Unlinking has a direct effect on delivery. After a Merchant Center unlink, Google Ads campaigns that rely on that Merchant Center product information stop serving ads [M], while the account's other campaign types keep serving [M]. Removing a Google Ads account from Business Manager removes its access to data from all connected Business Manager apps [M], and campaigns that rely on Merchant Center or Google Business Profile product information stop serving [M].

A suspended Merchant Center account has the same practical result: a banner appears in Google Ads and Shopping campaigns cannot serve until it is resolved [M]. A suspension decision can be appealed; the appeal link requires signing in to Merchant Center [M]. Google may stop a merchant from advertising after repeated or egregious violations [M].

Sources: F8, F57, F58, F59, F60, F61, F62, F63, F232, F234, F56

#### Keeping data current
Product data goes stale, and Google treats stale data as unusable.
- Merchant Center feeds must be refreshed every 30 days [M]. Data feeds expire 30 days after upload, and Shopping campaigns using an expired feed cannot serve [M]. Products expire from Merchant Center 30 days after their last refresh [M].
- A product uploaded with an expiration_date attribute stops serving after that date [M]. Products added directly in Merchant Center (by hand rather than by feed) do not expire [M].
- After you update product data, resubmit it by adding products from a file to Merchant Center or by submitting through the Merchant API (the programming interface for sending product data) [M].
- Changes to product inclusion or eligibility can take 24 to 48 hours to sync from Merchant Center to Google Ads [M]. Newly created or edited ads, assets, products or data sources take 24 to 48 hours to be reviewed for policy compliance [M].
- Countries and languages in the product data should match the countries chosen in the campaign settings [M].
- If a minimum order value (MOV) is set in Merchant Center, products priced below it do not show [M].

**Which system wins when a store platform is connected.** Shopify information always overwrites Merchant Center information, so product and store data changes should be made in Shopify only [M]. Ad campaign changes must be made in Merchant Center or Google Ads, because Shopify changes do not overwrite them [M]. Disconnecting Google Ads from Shopify leaves active Performance Max campaigns running without Shopify product data [M].

Worked example [I]: a feed was last refreshed on 1 March. If nobody refreshes or resubmits it, products begin expiring around 31 March. A campaign that depends on that feed stops serving from then. A fix submitted on 5 April still needs the 24 to 48 hour sync, so ads may not return until 6 or 7 April.

Sources: F64, F172, F214, F242, F244, F245, F246, F247, F300, F432, F436, F439, F67, F68, F316

#### Special programs that change the account rules
Some product types use Merchant Center differently. These are detailed in later sections; the account-level rules are:

| Program | Account rule |
|---|---|
| Vehicle ads | Need a dedicated Merchant Center account, because Vehicle ads are not part of the CSS program (comparison shopping service program) [M]. Each country and each state or province targeted needs its own account [M]. Vehicles for sale may be listed in only one state per account [M]. Selecting a Vehicle Feed in a campaign needs approved vehicle offers in the account [M]. Ad URLs must use the domain verified in Merchant Center [M]. |
| Hotel ads | Use Hotel Center, a separate account type, which must be active and linked to the Google Ads account [M]. One Google Ads account can link to several Hotel Center accounts but not to the same one twice [M]. After linking, the Hotel campaign type can take up to 72 hours to appear [M]. |
| Performance Max, Demand Gen, video | A Merchant Center account is a prerequisite for a Demand Gen product feed campaign [M]. A feed used with video ads needs the feed set up, Shopping ads enabled and the accounts linked [M]. |

Sources: F23, F90, F94, F123, F133, F140, F173, F176, F203, F212, F278, F279, F282

#### Common mistakes
- Trying to link a manager (MCC) account. It is not allowed [M].
- Approving from the wrong side: the request is accepted inside the account receiving it, by an admin [M].
- Editing product data inside Merchant Center for a Shopify-connected store; Shopify will overwrite it [M].
- Letting a feed lapse past 30 days [M].
- Choosing the wrong business country at setup; it cannot be changed [M].

Sources: F26, F48, F64, F67, F300

### 2.2 Product data: identifiers and core attributes

#### How product data is organised
Each product in the feed is described by named fields called attributes. Attribute names and supported attribute values must be submitted in English [M]. Some attributes are required for every product, some only in particular countries or categories, and some are optional. The attributes in this section tell Google which exact product you sell, and so decide whether the product can be matched, grouped and shown at all.

#### Core attribute table

| Attribute | Rule | What it drives |
|---|---|---|
| id | Each product needs a unique ID; the product SKU (stock keeping unit, your own internal product code) is used where possible [M]. The ID must stay the same when product data is updated [M]. | Identifies the product and its performance history. |
| link | Must use your verified domain and start with http or https [M]. Must not point to an interstitial page (a page shown in between, such as a pop-up gate) unless legally required [M]. The ads_redirect attribute must use the same registered domain as link [M]. | Where the shopper lands. |
| brand | Required for new products, except movies, books and musical recordings; optional for other products [M]. Up to 70 characters [M]. Should be clearly visible on the front of the product packaging or label [M]. | Matching and identification. |
| GTIN | See below. | Exact product match. |
| MPN | See below. | Fallback identification. |
| identifier_exists | See below. | Declares that no identifiers exist. |
| condition | Required for used or refurbished products; optional for new [M]. Values: new, used, refurbished [M]. | Shows the product state. |
| item_group_id | See below. | Groups variants. |
| color | If several colors, separate with a slash, such as Red/Pink/Blue, not run together [M]. | Variant description. |
| custom labels | Up to 5 per product, numbered 0 to 4 [M]. | Your own grouping for bidding. |

Sources: F434, F435, F441, F443, F252, F253, F254, F256, F447, F448, F473, F472, F236, F485

#### Brand
The brand attribute names the product's maker. Use your own brand name only if you manufacture the product or it is a generic brand category [M]. For compatible products (items made to fit another maker's product), the GTIN and brand must come from the manufacturer that actually built the product, not the original equipment maker [M].

Sources: F447, F448, F449, F450

#### GTIN
A [**GTIN**](14-glossary.md#gtin) (Global Trade Item Number) is the number printed under a product's barcode; it is the same everywhere in the world for one product, so it lets Google recognise that two shops sell the same item. Rules:
- A GTIN field allows up to 50 numeric characters, with up to 14 per value; spaces and dashes are ignored [M].
- EAN (European Article Number) values are 13 digits; JAN (Japanese Article Number) values are 8 or 13 digits [M].
- A GTIN must pass GS1 validation: a correct checksum digit (the last digit, calculated from the others to catch typing errors), and it must not fall in a restricted range with prefixes 02, 04 or 2 [M]. GS1 is the organisation that issues barcode numbers.
- A GTIN with GS1 prefix 98 or 99 is a coupon and is not valid for submission [M].
- ISBN and SBN codes (book numbers) count as GTINs [M].
- Do not put several identifiers into one comma-separated identifier value [M].

What happens depending on what you submit:

| Situation | Result |
|---|---|
| Incorrect GTIN submitted | The product is disapproved [M]. |
| Product has a GTIN but is submitted without one | May have limited visibility [M]. |
| Products missing a GTIN | A product feed diagnostic is raised [M]. |

Multipacks use identifiers that relate to the multipack [M]. Bundles use the identifiers of the bundle's main product [M]. If a GTIN-assigned product is customizable, submit the GTIN and set the bundle attribute to show customization [M]. The bundle attribute is required for bundles sold in Australia, Brazil, Czechia, France, Germany, Italy, Japan, Netherlands, Spain, Switzerland, the UK and the US [M] ([source](https://support.google.com/google-ads/answer/7052112?hl=en)).

Worked example [I]: a 13-digit EAN beginning 50... is a valid shape. One beginning 2... falls in a restricted range and fails validation. One beginning 99... is a coupon code and cannot be submitted. A 12-digit code is not an EAN (13) or a short JAN (8); whether it is accepted in another GTIN length is not stated here.

Sources: F367, F451, F452, F453, F454, F455, F456, F457, F458, F459, F463, F467, F484

#### MPN
The [**MPN**](14-glossary.md#mpn) (manufacturer part number) is the code the maker gives a product in its own catalogue. It is required only when the product has no manufacturer-assigned GTIN; otherwise it is optional [M]. Submit only manufacturer-assigned MPNs, using the most specific one [M]. The attribute allows up to 70 alphanumeric characters [M].

Sources: F460, F461, F462

#### When no identifier exists: identifier_exists
Some products truly have no GTIN or MPN, such as handmade goods. For those, set identifier_exists to no. The platform's rule: set it to no when a media item lacks a GTIN, an apparel item lacks a brand, or any other product lacks a GTIN or an MPN-plus-brand pair; do not set it to no if identifiers exist [M]. Two further points: submitting no for a product that has unique identifiers may get it disapproved [M], and an apparel item whose brand is unavailable should be set to no [M].

Decision example [I]:
1. A branded kettle with a manufacturer barcode: submit GTIN and brand; do not set identifier_exists.
2. A handmade candle with a brand you invented for it but no barcode and no manufacturer part number: submit brand; the pair MPN-plus-brand cannot be completed, so identifier_exists = no.
3. A branded kettle where you simply have not looked up the barcode: do not set no; look up the GTIN.

When Merchant Center flags brand, MPN or GTIN as missing or unrecognized, the fix is either to give the correct unique identifier or to state that none exists [M].

Sources: F313, F314, F463, F464, F465

#### Item group ID and variants
Many products come in versions: a shirt in three sizes and two colors. Each version is a separate product row with its own id, but shoppers should see them as one product. The [**item group ID**](14-glossary.md#item-group-id) (item_group_id) is the shared label that tells Google these rows are variants of one product.

Rules:
- The item_group_id allows up to 50 alphanumeric characters [M].
- Use a unique item_group_id for each variant group, preferably the parent SKU [M].
- Keep it unchanged when you update product data [M].
- When you give item_group_id, give the same item_group_title for every variant in that group [M].
- variant_option works with item_group_id and item_group_title to define the properties that differ between variants [M]. Variants can also differ by an attribute such as age_group [M].
- item_group_id is required for variant products sold in Brazil, France, Germany, Japan, the United Kingdom and the US [M] ([source](https://support.google.com/google-ads/answer/7052112?hl=en)).

Why it matters: in large feeds with identical or similar items, item_group_id avoids duplicate product images [M]. Responsive ads (ads that assemble themselves from feed items) do not repeat feed items that share the same item_group_id [M]. A Merchant Center feed used for App campaigns requires item_group_id to be set and the product data specifications to be followed [M].

Worked example [I]: a T-shirt with parent SKU TSH100 in red and blue, sizes S, M, L gives six rows. Each row has its own id (TSH100-R-S, TSH100-R-M and so on), but all six carry item_group_id TSH100 and the same item_group_title. Without the shared group ID, a responsive ad may show six near-identical pictures.

Sources: F305, F330, F466, F474, F475, F476, F477, F478, F479, F490, F504

#### Custom labels
A custom label is a free field you fill with your own value (for example "bestseller" or "clearance") so that you can later group products for bidding. Each product can have up to 5, numbered 0 to 4 [M]. Products do not need a value for every label [M]. Each label can hold at most 1,000 unique values across the Merchant Center account [M]. Custom labels may fail to sync to Google Ads when the Merchant Center attribute limit is reached or nearly reached [M]. Using them requires access to Merchant Center product data and adding the attribute to the products [M].

Sources: F236, F237, F238, F257, F431, F485

#### Other attributes in this part of the specification
- Product length, width and height accept values from 1 to 3000, with decimals, in cm or in [M].
- related_product needs three sub-attributes: relationship type, identifier type and identifier [M]. Relationship types include part_of_set, required_part, often_bought_with, substitute, different_brand and accessory [M]. identifier_type is gtin or id (a product ID in the data source) [M].
- Energy-efficiency class attributes apply only to products targeting Switzerland, Norway or the UK and not sold in the EU [M]. The class must be the legally required one, combined with the minimum and maximum classes to form a label [M]. Check EU energy efficiency rules or local law to see whether the certification attribute is required [M].
- Automatic product attribute updates require turning on the feature and setting up structured data on your websites [M].
- Product videos must be at least 720p (1280x720) [M].

Sources: F442, F444, F468, F469, F470, F471, F480, F481, F482, F483

#### Matching product IDs across systems
Reporting and remarketing need the ID on your website's tags to match the ID in the feed. Mismatches silently break reports.
- For retail dynamic remarketing, the item_id sent by the website must match display_ads_id or item_group_id in Merchant Center [M]. In the wider remarketing guidance, the retail identifier must match id, item_group_id or display_ads_id in the feed [M].
- Each cart data item ID (cart data is item-level purchase information sent with a conversion) must match an item ID in Merchant Center [M]. With Google Ads as the conversion source, use items.id [M]; items.item_id is for Google Analytics or Firebase [M]. items.quantity is a required integer [M].
- Do not change the Merchant Center id to match the transaction value; change the transaction value instead [M]. Changing a Merchant Center product ID overwrites that product and its performance history [M].
- If unmatched item IDs sit in a Merchant Center account not linked to Google Ads, link the two accounts [M].
- Google Tag Assistant can show which product IDs the page sends, so you can check them against Merchant Center or the source feed [M].
- Provide aw_merchant_id only when an item is submitted in several Merchant Center accounts, to choose which account supplies its data [M].
- Pass data only for the most relevant items to promote, not the whole list the user viewed [M].

Sources: F121, F122, F146, F149, F150, F151, F190, F350, F351, F398, F491, F492

#### Common mistakes
- Setting identifier_exists to no on a product that has identifiers [M].
- Submitting a made-up or mistyped GTIN, which causes disapproval [M].
- Changing the product ID or item_group_id during an update [M].
- Run-together colors instead of a slash-separated list [M].
- Putting several identifiers in one comma-separated value [M].

Sources: F465, F455, F252, F477, F472, F484

### 2.3 Product data: titles, descriptions and images

The title, description and image of a product are the three parts of your [**product data**](14-glossary.md#product-data) that a shopper actually sees. Everything else (price, availability, identifiers) is also shown or used, but these three decide whether a shopper recognises the product and whether Google's reviewers accept the listing. This section covers the rules for each, the length limits, how a product is placed into a category, and the limits for the image and text assets used in ad asset groups.

#### Naming and format rules for attributes
An **attribute** is one named field of a product record (for example `title` or `image_link`). Attribute names with several words are written with an underscore, as in `image_link` [M]. All free-form text attributes, such as `title` and `description`, must use the same language within one data source [M]. If you sell the same product in two languages, the feed must be split by language rather than mixing them in one source [I].

Sources: F623, F624

#### Title
The **title** is the product name that shows in the ad or listing. It is plain text of at most 150 characters [M]. Google's help page for product-feed ads separately says titles should usually be under 65 characters [M]. The two numbers answer different questions: 150 is the most the feed will accept, and 65 is the length that tends to display in full in the ad [I]. Put the words a shopper uses to recognise the product first, because anything past the visible length may be cut off [I].

Rules the help pages state for titles:
- No promotional text, no all-capital words and no gimmicky foreign characters [M].
- Variant details such as size or gender should not be placed in the title for the whole product family [M]; but each variant's own title must contain the feature that tells it apart, such as colour or size [M]. These two statements fit together as follows: the shared name is clean, and each separate product record carries its own distinguishing word. [I]
- A mobile device sold together with a contract must have "with contract" in its title [M]. Do not put the monthly payment amount in the title (a rule stated for vehicle financing offers) [M].
- A title created with generative AI must be submitted in the `structured_title` attribute; all other titles use `title` [M].
- `item_group_title` (the shared name for a group of variants) is text of up to 150 characters [M].
- `short_title` is used only by Demand Gen campaigns. It allows up to 150 characters, 5 to 65 are recommended, it is optional, and `title` must still be provided [M].

Worked example [I]. A bad title: `BEST CHEAP SHOES!!! FREE SHIPPING 50% OFF Buy Now Trail Running Shoes Waterproof` is 80 characters, under the 150 limit, but it breaks the rule against promotional text and capitals. A good title: `Trailrunner 3 Men's Waterproof Trail Running Shoes - Black` is 58 characters, inside the guideline of under 65, brand and model first, then the product type and the distinguishing colour. Adding `, Size 10` makes it 67 characters, a little over the guideline; the page also says to avoid size or gender in titles unless each variant is its own record.

Common mistakes: filling the title with sales words (policy problem, see section 2.8); using one title for every colour so that the shopper cannot tell which was clicked; mixing two languages in one data source.

Sources: F536, F625, F626, F627, F581, F651, F656, F657, F658, F801, F889, F914, F624

#### Description
The **description** is plain text of at most 5,000 characters [M]. Put the most important information first, because ads often cut descriptions off after 4 lines [M]. Do not begin with search-engine phrases, keyword lists or filler sentences [M].

A description may contain only product information. It must not hold links to your store, sales information, competitor details, or details about other products or accessories [M]. As with titles, a description created with generative AI must go into the `structured_description` attribute, and other descriptions use `description` [M].

Common mistakes: pasting shipping or promotion text ("free delivery this week") into the description; mentioning accessories sold separately.

Sources: F510, F511, F628, F629, F630

#### Images
Product images carry the largest share of a shopping ad, so Google's rules are the strictest here.

| Rule | Value | Notes |
|---|---|---|
| Submit the main picture | `image_link` attribute | The URL must be crawlable by Googlebot and Googlebot-image under your robots.txt [M] |
| Additional pictures | Up to 10, each link up to 2,000 characters (`additional_image_link`) | [M] |
| Minimum size for product images | 500 x 500 pixels | Stated as the new image size requirement [M] |
| Accepted formats | JPEG, WebP, PNG, non-animated GIF, BMP, TIFF | [M] |
| Aspect ratio for an ad to show a product | 0.6 to 1.4 (width divided by height) | Images in this range receive coverage [M] |
| Recommended shape | Square, 1:1 | Gives the best ad coverage [M] |
| Not allowed | Scaled-up images, thumbnails, promotional text, watermarks, borders, placeholder or generic pictures | [M] |

Why these rules exist: an image that is scaled up looks blurry in a large ad; text and borders crowd the product; a generic placeholder tells the shopper nothing about what they will receive [I]. Aspect ratio is width divided by height: a 1000 x 1000 image is 1.0 and passes; a 500 x 1000 image is 0.5 and falls outside the 0.6 to 1.4 range, so it cannot be used for coverage [I].

Further points:
- The image host must be reachable. A host that blocks or slows Google, or a site SSL certificate problem, stops the download and raises an error [M].
- Images created with generative AI must carry metadata marking them as AI-generated [M]. Images generated inside Google Ads are watermarked with SynthID and carry such metadata [M].
- `lifestyle_image_link` (a picture showing the product in use) is available only on browsy surfaces, and must be in a supported file format [M].
- Images used in image editing: selecting an image copies it into the AI image editor, and the original product image is saved to the Asset Library [M].
- Google may crop images chosen for product ads automatically; they can be edited later [M].
- Product video: files must not exceed 500 MB and must be in one of the listed formats, and you must own the licensing rights to any video or PDF used in marketing [M].
- Image checks outside the product feed (business data feeds used by dynamic remarketing and Display) use a different, older set of numbers: a recommended minimum of 300 x 300 pixels, a maximum of 11.4 MB and 6 million pixels, with JPG, JPEG, GIF or PNG files and an RGB colour profile for JPG and GIF [M]. Do not mix these numbers with the product feed rules above.

Sources: F512, F530, F535, F549, F556, F607, F608, F631, F632, F633, F634, F635, F636, F637, F638, F650, F653, F654, F655, F660, F802, F803, F909, F915, F916, F941, F942

#### Category: Google product category and product type
Two attributes place a product in a category tree, and they serve different purposes.

| Attribute | Whose tree | What to submit | Limits |
|---|---|---|---|
| [**Google product category**](14-glossary.md#google-product-category) (`google_product_category`) | Google's fixed list | Submit only one, the most relevant. Use either the full path or the numerical ID, never both; the numerical ID is recommended [M] | One value [M] |
| [**Product type**](14-glossary.md#product-type) (`product_type`) | Your own site structure | The full category path, not only the last level [M] | Up to 750 alphanumeric characters [M]. Only the first value is used for bidding and reporting in Google Ads Shopping campaigns [M] |

Why both exist: the Google category lets Google compare your product with others, and this is also what decides whether policy or feature rules apply; product type lets you divide your own catalogue for bidding [I]. A shirt could be `Apparel & Accessories > Clothing > Shirts & Tops` in Google's tree and `Men > Shirts > Casual` in yours [I].

Fixed mappings the help page names: mobile devices sold with a contract must use Mobile Phones, ID 267; tablets must use Tablet Computers, ID 4745; gift cards must use Gift Cards and Certificates, ID 53 [M]. A product with no identifiable category has no search interest data available in Google Ads [M].

Decision it drives: because only the first product type value is used for bidding, put the value you want to bid on in first place [I]. Product type can also be used to subdivide a [**product group**](14-glossary.md#product-group) up to five times [M].

Common mistakes: giving two Google categories, giving both path and ID, and listing only the last category level in product type.

Sources: F557, F620, F640–F648

#### Adult content flag
Set `adult` to yes only if the individual product contains nudity or sexually suggestive content [M]. Do not set it on a product just because the store sells such items elsewhere [I].

Sources: F649

#### Asset text and image limits in asset groups
Ad formats built from assets (such as Performance Max asset groups) use their own limits for the text and images you upload, which come from a different table than the product feed. As of December 2026 the help pages list:

| Asset | Limit or recommendation |
|---|---|
| Marketing images in an asset group | Up to 15 [M]; 15 marketing images and 5 logos can be uploaded [M] |
| Landscape image 1.91:1 | Required; recommended 1200 x 628, minimum 600 x 314, max 5120 KB, 4 or more images [M] |
| Square image 1:1 | Required; recommended 1200 x 1200, minimum 300 x 300, max 5120 KB [M] |
| Vertical image 4:5 | Optional; recommended 960 x 1200, minimum 480 x 600, 2 or more images [M] |
| Logo, square | Recommended 1200 x 1200 [M]; avoid mostly white logos on transparent backgrounds [M] |
| Logo, landscape 4:1 | Optional; recommended 1200 x 300, minimum 512 x 128, max 5120 KB [M] |
| Description lines | Required, at most 90 characters, minimum 2 and maximum 5 [M] |
| Short description | One, up to 60 characters [M] |
| Videos | Up to 5 per asset group [M] |

Other rules: text may cover no more than 20 percent of an image [M]; an image may be cropped horizontally up to 5 percent on each side to fit some spaces [M]; images should be high resolution with clear subjects [M]; remove non-functional buttons, arrows or clickable overlays [M]; avoid oversized logos and solid empty bars [M]. Text length limits are the same in all languages, except that in Korean, Japanese and Chinese each character counts as 2 [M]. White space around a logo should be 1/16th of the logo size [M]. Images must be .jpg or .png of at most 5 MB [M].

Worked example [I]. A Japanese description line of 40 characters counts as 80 against the 90 limit, so it fits; 50 characters would count as 100 and be rejected.

Text customisation and automation: Google shows its customised text assets only when it predicts they will perform better than the headlines and descriptions you wrote [M]; Google recommends keeping text customisation on [M]. In a Performance Max campaign you can opt in or out of image enhancement with the Enhancement box in the Images tile [M]. Dynamic image assets let machine learning pick images from your landing page [M]. Ad Strength rates asset quality as low, good or best [M]. For App campaigns Ad Strength is based on the number and types of assets; for Performance Max with a Merchant Center feed, it and the asset performance ratings describe asset quality (both are true under their own campaign type) [M]. Images with a visible human presence are stated to outperform other image assets [M]. For product-feed ads, only one ad-level headline and one description can be used [M]. To reach Excellent Ad Strength and stop auto-generated videos you must upload your own videos in horizontal, square and vertical formats [M].

Sources: F506, F507, F508, F509, F513, F522, F523, F533, F534, F537, F538, F554, F559, F560, F568, F586, F587, F588, F589, F590, F592, F593, F594, F880, F881, F883, F884, F896, F897, F898, F899, F900

#### Keeping the feed text and images current
Keep Merchant Center feed data accurate and up to date by improving titles, descriptions and product images [M]. Loyalty program details (name, description, signup URL, tiers) are entered in Merchant Center, not in the ad [M].

Sources: F558, F591

### 2.4 Product data: price, availability and shipping

Price, stock status and shipping cost are the attributes that Google checks against your website. If the feed says one thing and the landing page says another, the product is disapproved, because the shopper would be misled [I]. This section explains each attribute's format, the matching rule, tax and shipping handling, and sale prices.

#### Price
The `price` attribute is the regular price of one product as a number followed by a three-letter currency code in the ISO 4217 standard, with a dot as the decimal mark [M]. Example [I]: `29.99 USD`. Prices in a feed must include that currency code [M].

Rules:
- **Tax.** For the US and Canada the price must exclude all taxes. For other countries it must include VAT (value added tax) or GST (goods and services tax) [M]. Sales tax must follow the local region's laws; some regions require tax-inclusive prices while others expect tax to be added at checkout [M].
- **Who can buy at that price.** The price must be one any customer can pay without joining a membership programme [M]. Where the loyalty programme feature is supported, member prices go in the loyalty program attribute, not in `price` or `sale_price` [M].
- **Bulk or bundles.** For bulk, minimum-order, bundle or multipack products submit the total price of the minimum quantity that can be bought [M]. Worked example [I]: a pack that must be bought as 6 bottles at 2.50 USD each is submitted as 15.00 USD.
- **Zero.** A price of 0 is not allowed, except for mobile devices sold with a contract and physical goods sold with a subscription [M]. A maximum retail price of 0 is likewise allowed only for mobile devices sold with a contract [M].
- **Units.** Each item needs one unit price sent as a valid number, such as 12.50 [M].
- **Subscriptions.** For mobile and wireless subscriptions, price is the total due at checkout [M]. Google may round the subscription amount up for display, but your submitted value must match your site exactly, and the offer terms must be on the landing page [M]. For physical goods subscriptions, `price` must be present and set to 0, and price and sale price are then ignored and not shown [M]. Mobile and wireless subscriptions are supported only for watches, mobile phones, tablets, prepaid cards and SIM cards, and GPS tracking devices [M].
- Out-of-stock items must still show their price clearly on the landing page [M].
- **Formatted price.** In ad feeds for dynamic remarketing a formatted price is at most 20 characters and, if included, replaces Price in the ad; it is recommended alongside Price but not when prices change often [M].
- Vehicle feeds have their own price rules (all-in price, drive-away price and so on), covered in the vehicle section.

Sources: F685, F739, F753, F754, F792, F793, F795, F808, F811, F812, F813, F814, F815, F817, F826, F827, F828, F829, F830, F831, F832, F873

#### Matching the landing page
**The matching rule.** The price in the data source and in structured data (the machine-readable markup, such as schema.org, that your page carries) must exactly match the price on the landing page [M]. It must match the single price shown there [M]. For local inventory the price on the landing page must match the price in the local inventory feed for the same store code [M]. When a sale starts or ends, the price in the data source must be updated [M].

**What causes mismatches.** Besides a plain difference in the number, a price mismatch can be caused by an inconsistent currency or by shipping costs that are not set up correctly [M]. The page tells you to keep the price identical across feed, landing page and structured data, with a currency that matches the target country [M].

**After the fix.** Corrections to feed price mismatches can take 24 to 48 hours to show after a re-crawl [M]. Corrected store data can take 24 to 72 hours to appear on the Needs attention page [M].

Worked example [I]. The feed says 49.00 USD, the page says 54.00 USD after a price change at 09:00. The product stays at risk of disapproval until a new feed upload or an automatic update brings the feed to 54.00, and then a further 24 to 48 hours for the re-crawl.

Keeping data current: update product data frequently or whenever inventory changes [M]; keep the offer's title, image, URL, price and sale price current [M]. The Merchant Center setting for automatic item updates exists to let Google update price and availability from structured data (see the AI-assistant claims below).

Sources: F676, F685, F686, F694, F740, F741, F745, F751, F752, F780, F786, F787

#### Sale price and sale dates
- `sale_price` is submitted together with `price` set to the non-sale price [M]. A sale price must be lower than the regular price [M]. The sale price attribute is also a number followed by an ISO 4217 currency code [M].
- `sale_price_effective_date` holds the start and end of the sale, separated by a slash, up to 51 characters [M]. It should be included for sale prices [M]. If you submit no date, the sale price applies at all times [M].
- A Sale layout tag may show for items whose `sale_price` is lower than `price` [M]. Sale price annotations and promotions require the `promotion_id` attribute to be mapped correctly in the feed [M].
- Loyalty member prices must not be submitted as sale prices where the loyalty programme is supported [M].

Worked example [I]. Regular price 80.00 USD, sale 60.00 USD, sale from 2026-11-27T00:00 to 2026-11-30T23:59 (written as start/end with a slash). The sale is 25 percent off (20 / 80). With no date, 60.00 USD would apply permanently.

Common mistake: forgetting to update the data when the sale ends, leaving the sale price in force and mismatching the page.

Sources: F687, F745, F785, F789, F794, F816, F817, F818, F819, F874

#### Availability
`availability` accepts four values: in_stock, out_of_stock, preorder and backorder [M]. Set it to in stock as soon as the item can be bought [M].
- Preorder and backorder products must also include the `availability_date` attribute [M]. The date uses ISO 8601 format, at most 25 alphanumeric characters, and for a preorder at most one year in the future [M].
- Do not set availability to out_of_stock merely to pause a product [M].
- Keep the status current in the feed [M].
- For pickup later: when the pickup service-level agreement (SLA, the promised time to be ready) is in product data, availability must be in_stock; when it is in inventory data, availability must be out_of_stock. The landing page or checkout must show the option to pick up on a later day [M]. Local inventory ads need the price and availability on your site to be correct for the specific store [M].

Sources: F683, F723, F724, F725, F726, F751, F788, F806, F807, F809, F810, F837

#### Unit pricing
Some products must show price per standard unit, such as per kilogram or per litre (products sold by weight, volume or length often must) [M]. Three attributes work together:
- Unit pricing measure: the product size without packaging, a positive number with a unit [M].
- Unit pricing base measure: accepts the integers 1, 2, 4, 8, 10 and 100, and the metric combinations 75cl, 750ml, 50kg and 1000kg [M].
- Both must use the same unit of measure [M]. Variants share an item group ID but have different unit pricing measure values [M].

Worked example [I]. A 500 g pack at 4.00 USD with base measure 100 g: price per 100 g is 4.00 / 5 = 0.80 USD.

Sources: F756, F820, F821, F822, F823, F824, F825

#### Product weight and dimensions
Product weight accepts 0 to 2000, with decimals, in lb, oz, g or kg; enter the actual assembled weight, and for a multi-piece product or bundle include all pieces [M]. Use the same unit for length, width and height, otherwise the dimensions will not display [M].

Sources: F833, F834, F835, F836

#### Shipping
**Cost.** The shipping cost excludes government-imposed fees such as import duties and recycling fees, and includes any extra fees you charge that are not already in the product price [M]. The shipping `price` accepts 0 to 1000 USD [M]. Shipping label is at most 100 characters [M].

**Carrier shipping.** Set exactly one price: a manual flat price or a carrier price; and choose either a fixed transit time or a carrier transit time [M]. The origin postal code must be the domestic ZIP; for the UK use the outward code [M]. Submit shipping weight when you use carrier-calculated rates or weight-based services in account settings [M].

| Item | Limit |
|---|---|
| Shipping weight | 0 to 2000 lb (imperial) or 0 to 1000 kg (metric); units lb, oz, g, kg [M] |
| Shipping length, width, height | 1 to 150 inches or 1 to 400 cm; if you submit one, submit all three, in one unit [M] |

Without shipping dimensions, carrier rates are computed from shipping weight instead of dimensional weight [M]. Google does not add an oversize surcharge automatically; set the cost with the shipping attribute for large or oversized packages [M].

**Timing.** Transit and handling business days default to Monday to Saturday unless customised; with no country given, transit applies to all countries [M]. If no cutoff timezone is given, the destination's timezone is used [M].

**Thresholds.** The minimum order value and the free shipping threshold must use the same currency as the offer's price [M]. Worked example [I]: free shipping above 50 USD must be written in USD if prices are in USD.

**Returns.** The return shipping fee is required and defaults to 0; a fee type is required when a fee is submitted: DEDUCTED_FROM_REFUND or CUSTOMER_RESPONSIBILITY [M]. Return attribute values without a header are read in the order country, window days, item condition, method, shipping fee [M].

**Other.** For on-display-in-store offers a shipping policy URL is required [M]. Tax and shipping changes made in WooCommerce apply to Merchant Center right away [M]. For warranty values, do not use quotation marks (example `6:year`); with no unit, month is assumed [M].

Sources: F673, F737, F804, F805, F838, F839, F840, F841, F842, F843, F844, F845, F846, F847, F848, F849, F850, F851, F852, F853, F854, F855, F856, F857, F858, F859, F860, F861

#### Landing page access
Landing pages must be publicly reachable with no sign-in [M], reachable by Google's AdsBot and returning status 200 OK [M], and have fewer than 10 redirects [M]. A subdomain needs its own robots.txt that also allows AdsBot-Google [M].

Sources: F864, F865, F866, F867

### 2.5 Product data: variants and apparel

A **variant** is one version of a product that differs in a few attributes such as size or colour. Each variant is its own product record with its own [**item group ID**](14-glossary.md#item-group-id), a value shared by all variants of the same product, so that Google can show them together and tell them apart [I]. Apparel gets extra required attributes because shoppers filter by size, colour, gender and age.

#### Which attributes are required
| Attribute | Required when | Allowed values and limits |
|---|---|---|
| `age_group` | Apparel targeted to Brazil, France, Germany, Japan, the UK or the US, and every product with an assigned age group [M] | newborn (0-3 months), infant (3-12 months), toddler (1-5 years), kids (5-13 years), adult [M] |
| `gender` | Apparel targeted to the same six countries, and every gender-specific product [M] | male, female or unisex [M]. For some categories such as Shoelaces it is recommended, not required [M] |
| `color` | Apparel in those countries, and every product sold in different colours [M] | Up to 100 alphanumeric characters, up to 40 per colour; list the primary colour first [M] |
| `size` | Clothing and shoes in the listed countries, and any product sold in several sizes [M] | Combine multi-dimension sizes into one value [M]. One-size items may use one_size, OS, one_size fits_all, OSFA, one_size_fits_most or OSFM [M] |
| `size_type` | Optional | regular, petite, maternity, big, tall or plus, up to 2 values [M] |
| `size_system` | Optional | US, UK, EU, DE, FR, JP, CN, IT, BR, MEX, AU, up to 2 values [M] |
| `material` | Optional | Up to 200 characters; for several, a primary then up to 2 secondary, separated by / [M] |
| `pattern` | Required when it distinguishes variants; optional otherwise [M] | Up to 100 characters [M] |
| `variant_option` | Optional | Up to 30 values and 5,000 characters in total; each name and value up to 250 characters [M] |
| `multipack` | When you sell a merchant-defined multipack | Put the quantity here, not in `size` [M] |

Age group, colour, size and gender are the attributes that Merchant Center can flag as missing [M]. All required attributes, such as age_group and condition, must be in the feed [M].

Worked example [I]. A jacket sold in 3 colours and 4 sizes is 12 product records (3 x 4). All 12 share one item group ID; each has its own colour and size and its own ID. A man's jacket sold in the US needs age_group adult, gender male, one colour and one size, because it is apparel for a listed country.

#### Grouping and titles
Variants share the same item group ID [M]. Avoid variant-specific attributes such as size or gender in product titles [M], but give each variant's title a distinguishing feature such as colour or size [M] (see section 2.3 for how these fit together). Common mistakes: leaving out size on a shoe (missing-attribute issue); putting 'S/M/L' into one `size` field for a single record instead of making one record per size [I]; putting a pack quantity in size instead of `multipack`.

#### Variant specifics from other sections
Unit pricing variants share an item group ID but have different unit pricing measure values (section 2.4) [M]. For physical goods subscriptions, apparel is a supported category [M].

Sources: F822, F888, F889, F905, F914, F917, F919–F938

#### Image sizes: product feed versus asset uploads
Product images for the feed must be at least 500 x 500 pixels under the new requirements [M]. The 300 x 300 figures that you may meet on other help pages belong to asset uploads and older data-feed pages, not to the product feed (section 2.3) [I]. A separate dated change applies to vehicles: from 31 January 2027 the minimum vehicle image size is 500 x 500 pixels for every product category [M].

Sources: F885, F915

### 2.6 Feeds and submission

#### Two different things are called a "feed"
Google's help pages use the word "feed" for two separate jobs, and mixing them up is the most common source of confusion in this area.

1. A [**product feed**](14-glossary.md#product-feed) is the file or connection that carries your [**product data**](14-glossary.md#product-data) (one row per product: title, price, availability and so on) into Merchant Center. Shopping ads decide where to show from this data, not from keywords you choose [M]. Google uses the submitted data to build the ads automatically and to match products to searches [M].
2. A business data feed lives inside Google Ads. It is a spreadsheet-like file (for example a page feed, which lists web addresses, or an ad customizer feed) that Google Ads reads to drive other ad types. It is not the file that lists your products for Shopping [M].

The rest of this section covers the first kind first, then the second, because the help pages for the second kind contain the detailed upload rules.

Sources: F1319, F1344, F1068

#### How product data gets into Merchant Center
At sign-up, Google can add product data from your online store automatically, or you can upload it manually [M]. After that, any change is made by updating the data and sending it again: either upload a feed file or submit through the Merchant API (the programming interface Google offers for sending product data) [M].

| Route | What the help pages say |
|---|---|
| Automatic from the online store | Offered at sign-up [M] |
| Manual upload of a feed file | Used to resubmit after updating product data [M] |
| Merchant API | Alternative way to resubmit after updating [M] |
| Shopify connection | When the connection is removed, Shopify product data and new conversion data stop being shared with Google Ads [M] |
| WooCommerce (Woo) | You must install and set up the Google Listings & Ads extension from the Woo Marketplace before using Performance Max with Woo [M] |

Sources: F1153, F1021, F1162, F1214

#### Data sources, language and feed label
A product data source is the named container inside Merchant Center that receives one feed. Two settings on it matter because they cannot be edited later:

- Its language and its **feed label** (a short name that groups products, often used to separate countries) cannot be changed once the data source exists [M].
- A feed label can be set only at the moment a new data source is created, and only if the Advanced data source management setting is turned on [M].

Why this matters: if you want a second country or language, the way to get it is a new data source with its own label, not an edit of the old one [I].

Where the label appears in Google Ads: a campaign's product filter value must match the feed label exactly [M]. A separate rule says inventory filters are not case sensitive, while product filters and feed labels must match [M]. Read together, a campaign filter that says "uk-en" will not pick up a label "UK-EN" [I]. In campaign setup, all available feeds are selected by default and you can pick one or several feeds by label [M]. Performance Max campaigns include local inventory products automatically when all feed labels are used [M].

One further switch can silently stop everything: deselecting "All" for the online store on a data source disables free listings, Shopping ads and Display ads for it [M].

Sources: F983, F984, F985, F993, F1106, F1107, F1230

#### Supplemental feeds
A [**supplemental feed**](14-glossary.md#supplemental-feed) is an extra feed that adds or overrides attributes for products already in your main feed, without resending the whole catalog [I]. The only use the help pages describe in detail here is cost of goods sold (COGS, what a product costs you to buy or make): you can supply estimates or exact values per product through a supplemental feed [M]. If the `cost_of_goods_sold` attribute is absent, metrics such as COGS and gross profit show no values in reports [M].

Worked example [I]: a product sells for 80.00 USD and its COGS value is 50.00 USD, so gross profit per unit is 80.00 − 50.00 = 30.00 USD. Without the attribute the report cannot compute that 30.00 USD figure and leaves it blank.

Sources: F988, F989

#### Updating and checking after submission
1. Fix the problem in your product data.
2. Resubmit: upload the feed again or send it through the Merchant API [M].
3. Open the Needs attention tab under Products and request a review [M].
4. Wait. Crawling and indexing of products in Google Ads can take a few hours or even a few days [M]. For store data, a fix can take 24 to 72 hours to show on the product's Needs attention page [M].

Fix attribute-level errors (such as missing store codes or mismatched prices) before requesting the review [M].

Common mistake: requesting a review before the data is corrected. The review looks at what you submitted, so a repeated review with unchanged data only repeats the result [I].

Sources: F1021, F959, F1228, F1191, F1193

#### Business data feeds in Google Ads: file rules
These rules come from the help pages for feeds uploaded inside Google Ads (for example page feeds and ad customizer data), not from Merchant Center.

| Rule | Detail |
|---|---|
| File types | .csv, .tsv, .xls or .xlsx [M] |
| Column names | Must match the letters and spaces in the spec; attribute header names must not be changed or the template will not be read correctly [M] |
| Required columns | A missing required column gives an error; add all required columns [M] |
| Extra columns | Columns not in the spec give an error; remove them [M] |
| Adding a column later | Not possible on an uploaded feed; create a new feed instead [M] |
| URLs | Must start with http:// or https:// [M] |
| Contextual keywords | Separated by semicolons [M] |
| Capital letters | One page says feeds should not use capital letters because ads with them are disapproved [M] |
| Markets | Products sold in different markets need a separate feed for each language and currency [M] |
| Limits | Each account has limits on the number of feeds and feed items [M] (the page gives no figures) |
| Item IDs | Must be in the feed because the Google tag uses them to match list members to products they viewed [M] |
| Personal data | The feed, tag and campaign must not use or collect personal or sensitive information about visitors [M] |
| Templates | You can download a template CSV by choosing Ad customizer data or Page feed [M] |
| API | Feed items can also be managed through the Google Ads API [M] |

Bulk uploads that change sitelinks or other feeds need an ACTION column whose values are SET, ADD or REMOVE, and the first row must hold the column headers [M].

Sources: F1068, F1069, F1073, F1083, F1084, F1070, F1085, F1086, F1197, F1071, F1072, F1079, F1078, F1088, F1080, F1129, F1130

#### Business data feeds: review timing and error checking
- Feed items are reviewed only once the campaign and ads are enabled, and are used in ads only after approval [M].
- Most feed items are reviewed within 3 business days; a new feed can take up to 4 business days, or longer depending on site traffic, to finish policy review [M].
- Image or address errors can take 3 to 4 hours to appear after upload, so check the feed 3 to 4 hours after processing [M].
- Items that are unavailable or do not meet the specs are excluded from ads; items that violate policy are Disapproved and cannot be used [M].
- Products that have never been visited are not reviewed [M].
- After an upload, the Actions column in upload history offers Download results for successful uploads and Download errors to find fixes. A failed bulk upload shows its error count in the Results column [M].

Worked example [I]: you upload an image feed at 09:00 on a Monday. Image errors may not appear until 12:00 to 13:00, so a clean-looking screen at 09:30 does not mean the feed is clean.

Sources: F1074, F1075, F1082, F1076, F1077, F1081, F1210, F1248, F1211, F1206

#### Page feeds
A page feed lists web addresses you want Google to use for dynamic ads and for URL expansion [M]. Rules from the help pages:

- Multiple custom labels in one row are separated by semicolons, and one URL can carry up to 20 labels [M].
- Replace redirect URLs with the final destination URL; cross-domain redirects are disapproved and should be removed [M].
- Remove pages that Google's ad crawler (AdsBot) cannot crawl or that have crawl problems, and remove invalid URLs [M].
- A feed with duplicate URLs returns an error on upload [M].
- If you target both the Google index and a page feed, custom-label targets still serve only pages from the feed [M].
- Pages can be excluded by adding their custom labels as URL exclusions [M].

Sources: F1000, F1099, F1100, F1101, F1203, F1102, F1105, F1103, F1104, F1043

### 2.7 Product diagnostics and issues

#### What diagnostics are and where to find them
**Product diagnostics** are the status and issue messages Google shows for each product so you can see why it is or is not serving. They show the status of your inventory at account, campaign, listing group and ad group levels [M]. Product issues are available for Standard Shopping and Performance Max campaigns, in the Products subtab and on the product detail page [M]. For Performance Max they appear only when a Merchant Center account is linked to the campaign [M]. (A listing group is the Performance Max counterpart of a Shopping product group; see 2.9.)

| Place | What it shows |
|---|---|
| Products tab, account level | Product information for all eligible campaigns [M] |
| Products tab, campaign level | Only products included in that campaign [M] |
| Issues column | Sits to the right of the Product status column [M] |

Fixing the issues listed in the Issues column addresses the errors that prevent or limit product performance [M]. "No issues" means no problems were found with the product or its performance and that the product is active in at least one campaign [M].

Sources: F1178, F1156, F1157, F1233, F1150, F1158, F1179, F1159

#### Issue types
Three kinds of cause appear in the help pages.

1. **Missing or wrong data.** A "missing value" issue means a required attribute has no value in the product data [M]. A required attribute must be submitted or the product cannot serve in ads and free listings [M]. Example: `size` is required for free listings of clothing and shoes, and `age_group` for all products in Apparel & Accessories [M].
2. **Policy.** A product that violates Shopping ads policies must be approved before it can serve [M]. See 2.8.
3. **Campaign or bidding state.** Products can be ineligible to serve if they are disapproved or out of stock [M]; limited eligibility can come from low bids (see below).

Account-level issues must be resolved before a Shopping campaign can serve at all [M].

Sources: F1160, F1270, F1273, F1272, F1218, F1200, F1161

#### Why a product is "Not eligible" and how to fix it
The help pages give a one-to-one list of causes and fixes. Each line is a fact: a status, then the action that clears it.

| Cause | Fix |
|---|---|
| Product was manually paused | Remove the pause attribute from the product data [M] |
| Campaign containing the product is pending | Change the campaign start date [M] |
| Campaign containing the product is paused | Enable that campaign [M] |
| Ad group containing the product group is paused | Enable that ad group [M] |
| Asset group containing the product was removed | Create a new asset group [M] |
| Product is in no product groups | Create a new ad group and product group [M] |
| Campaign including the product was removed | Create a new campaign that uses product data [M] |

For products with the status Eligible (limited), review the Product issues column, which gives suggestions such as fixing missing attributes or adjusting bids [M]. When the cause is a low maximum CPC (cost per click, the most you will pay for a click), Google suggests raising the maximum CPC in the affected campaigns or groups, or adding the product to a Performance Max campaign [M].

Pause timing: a product can be paused for up to 14 days; paused for longer, it is disapproved [M]. To stop a product only for free listings, or for a long time, use the `excluded_destination` attribute instead of pausing; this keeps the item out of Shopping ads or free listings while it stays in Merchant Center [M].

Worked example [I]: you pause a product on 1 March. On 15 March the pause reaches 14 days; on 16 March it has been paused more than 14 days and will be disapproved, so a pause meant to last a month should be an `excluded_destination` setting instead.

Sources: F1291, F1292, F1293, F1294, F1295, F1296, F1152, F1151, F1298, F1202, F1275, F1274, F1240

#### How long fixes take
| Event | Wait |
|---|---|
| Crawling and indexing of products in Google Ads | A few hours, sometimes a few days [M] |
| Store data fix to appear on the product's Needs attention page | 24 to 72 hours [M] |
| Needs attention page after a fix in general | May take some time to update [M] |
| New or updated custom labels to be usable in Google Ads product groups | 24 to 48 hours [M] |
| New Shopping campaign policy review | 1 to 2 days [M] |
| Saving edits to an ad (new ad review) | Usually 24–48 hours [M] |
| Ad review waiting period before judging performance | At least one week after approval, because earlier data is incomplete [M] |

After the fix, re-upload the feed and request a review in the Needs attention tab under Products [M].

Sources: F1228, F1191, F1192, F1355, F1226, F1166, F1196, F959

#### Ad disapprovals versus product disapprovals
A disapproved Shopping listing can be fixed or appealed [M]. A policy decision can be appealed from the Google Ads account through Policy manager [M]. An ad that fails review gets the status Disapproved and the advertiser is notified [M]. Retailers who try to bypass Google's review processes are not allowed to list Shopping products [M].

Sources: F1198, F1224, F1165, F1199

#### Conversion diagnostics (cart data)
A separate diagnostics tool checks conversions that share cart data (what was bought, item by item). Open it from the Goals icon in Google Ads, then Diagnostics [M]. The card appears only when conversions with cart data are being shared in transactions [M]. An Item ID parameter must be sent for every product sold in a conversion [M]. After corrections, allow 24–48 hours for errors to resolve [M].

Sources: F1187, F1188, F1190, F1189

### 2.8 Shopping policies

#### The four policy areas
Shopping content must follow the Shopping ads policies, which differ from the general Google Ads policies [M]. They cover four broad areas: prohibited content, prohibited practices, restricted content and site requirements [M]. Dynamic ads and Shopping ads use the same product data source but are subject to different policies [M]. Ads in AI Overviews and AI Mode are also covered: all Google Ads policies apply there [M].

Merchants are always responsible for complying with applicable laws and Google's policies everywhere their ads show [M].

Sources: F1266, F1250, F1358, F1246, F1260

#### Prohibited content and typical causes
| Area | Examples the help pages give |
|---|---|
| Dangerous products | Recreational drugs, weapons, ammunition, explosives, fireworks, tobacco products [M] |
| Dishonest behavior | Hacking software, fake documents, academic cheating products [M] |
| Unfair advantage | Retailers trying to gain an unfair advantage in Shopping campaigns, or bypassing review [M] |
| Malicious or low-value | Malicious content and low-value sites focused on traffic generation [M] |
| Poor user experience | Certain content types where Google does not offer an optimal experience [M] |

A disapproval for weapons or drugs in video ads is fixed by removing all depictions of weapons, smoking and recreational drugs [M]; this is a statement about ad creative, not product data.

Sources: F1251, F1252, F1253, F1361, F1360, F1225

#### Prohibited practices: accuracy and presentation
- Listings must not misrepresent you or your products; they must be accurate, realistic and truthful [M].
- Listings must be clear and professional in appearance, and gimmicky wording or symbols, such as FREE or a letter-substituted version of it, do not meet editorial requirements [M].
- Product data should match landing pages and include descriptive titles and descriptions [M].
- Do not remove IPTC DigitalSourceType metadata (a hidden label saying how an image was made) from generative AI images, including images made in Product Studio [M].

Sources: F1254, F1261, F1262, F1340, F1385

#### Restricted content
| Category | Rule |
|---|---|
| Alcohol | Must not violate applicable laws and industry standards in any targeted location; must not imply drinking improves social, sexual, professional, intellectual or athletic standing, or provides health or therapeutic benefits; must not portray excessive, binge or competition drinking positively [M] |
| Healthcare | Restricted: over-the-counter medication, prescription drugs, unapproved pharmaceuticals and supplements, pregnancy or fertility products [M] |
| Adult-oriented products | Shown only to an appropriate adult audience [M] |
| Political content | Must comply with applicable laws and industry standards in every targeted location, and with any election silence periods [M] |
| Children and teens | Personalization is disabled and sensitive categories restricted; high fat, sugar or salt foods and drinks are now prohibited from targeting minors [M] |

Sources: F1255, F1256, F1257, F1258, F1259, F1268, F1362, F1363, F1365, F1364

#### Enforcement
Google may disapprove violating listings, temporarily cap impressions for some accounts flagged by Google AI, or suspend accounts for repeat or egregious violations [M]. It may restrict or block listings or suspend accounts when it finds harmful content or behavior [M]. For promotions, policy violations temporarily suspend your ability to apply promotional offers [M].

Sources: F1359, F1264, F1235

#### Data and site requirements that commonly cause disapproval
- A missing required attribute: the product cannot serve in ads or free listings [M].
- Shipping costs are required for Shopping ads and free listings in Australia, Austria, Belgium, Canada, Czechia, France, Germany, India, Ireland, Israel, Italy, New Zealand, Japan, the Netherlands, Poland, Romania, South Korea, Spain, Switzerland, the UK and the US [M].
- Products with Installment: available for Shopping ads and free listings in Latin America for all categories, and elsewhere only for wireless products and services [M].
- Return settings: the product-level `return` attribute overrides account return policies for one product and should be used sparingly; the policy URL should link to that product's exact return policy; the return policy label is at most 100 characters; with no label, the default return policy applies [M].
- Related products: give each its own `related_product` attribute, not a comma-separated list [M].
- Targeting beta countries: allowed as target countries, but some products shown there may not be eligible in every location [M].
- Excluded countries for Shopping ads use 2-character ISO 3166-1 alpha-2 country codes and the setting exists only for Shopping ads [M].
- Vehicles: Targeting Shopping ads or free listings is not supported for vehicle sales and can cause disapproval or limited visibility; the account used for Vehicle ads should not run Shopping ads or free listings [M]. Google automatically disables them when enabled in an account that also runs Vehicle ads, and they are permanently disabled after allowlisting for Vehicle Ads in the EEA or UK [M].
- Conversion tracking: opting out turns off tracking for both ads and free listings [M].

Sources: F1270, F1276, F1271, F1277, F1389, F1278, F1279, F1280, F1386, F1281, F1390, F1387, F1388, F1217, F1238, F1236, F1237, F1221

### 2.9 Shopping ads and product groups

#### What a Shopping ad is
A [**Shopping ad**](14-glossary.md#shopping-ad) is an ad built from one product's data (image, title, price, store) rather than from text you write. It needs product information in Merchant Center and a Performance Max or Shopping campaign in Google Ads [M]. Google decides where it shows using the product data, not keywords [M]. More than one of your Shopping ads can appear for the same search, and a Shopping ad can appear next to a text ad [M].

Setup order in the help pages: add products to Merchant Center, then link the Google Ads account to Merchant Center, and check the Shopping ads requirements before creating the campaign [M]. The Shopping ads marketing method must be enabled in Merchant Center [M]. Text customization with Final URL Expansion is not available for Shopping ads [M].

Where they run: by default Shopping campaigns show ads on the Google Search Network and Google search partners [M]; to limit placements, uncheck the networks you want to exclude [M]. By default they show ads only for products sold on the online website [M]; regular Shopping campaigns must be enabled for local to show local inventory products [M]. Selecting All countries and territories limits ads to countries where your products are sold [M]. Existing Search, Shopping and Performance Max campaigns automatically qualify to show ads in AI Overviews and AI Mode, with no new campaigns or separate budgets needed; both text and Shopping ads can appear there [M].

In countries in the Comparison Shopping Service (CSS) program, you run Shopping ads through one or more CSSs (companies that submit your products for comparison shopping) you choose [M]. In the EEA and Switzerland the same applies: one or more Shopping Comparison Services of your choice [M].

Where Performance Max is concerned: for retailers, it integrates Shopping ads to showcase products [M]. Section 2.10 covers it.

Sources: F1336, F1344, F1346, F1311, F1312, F1314, F1304, F1320, F1349, F1331, F1369, F1316, F1323, F1350, F1337, F1338, F1339, F1313, F1345, F1371, F1322

#### Product groups
A [**product group**](14-glossary.md#product-group) is a set of products from your Merchant Center data that you bid on together, defined by attributes such as brand, category, item ID or custom label. A product must belong to a product group to be eligible to show in Shopping ads [M]. A product group includes only products that match all the criteria you select [M]. By default Shopping ads match searches to products from your entire Merchant Center inventory; with filters set, only products matching the defined groups can show [M].

How a new campaign starts: one ad group holding one product group called All products, covering all inventory, with the default max CPC bid set during ad group creation [M].

Rules:
- Product groups can be split only by attributes supplied in your Merchant Center product data [M].
- A subdivided product group cannot have its own bid; bids are set on the undivided groups [M].
- Each Shopping ad group can contain up to 5,000 product groups [M].
- Up to five custom labels can be created in product data for subdividing [M]. Custom labels are for internal management and are never shown to customers [M].
- New or updated custom labels can take 24 to 48 hours to become usable in product groups [M].
- Changing attributes in the data source does not update existing product groups; update them manually [M].
- If you save subdivisions without reviewing bids, new groups inherit the bid of the group that was subdivided [M].
- Excluded products can still get impressions and clicks for up to 48 hours [M].

Worked example [I]: All products has a max CPC of 0.50 USD. You subdivide by brand into Brand A, Brand B and Everything else, and save without editing bids. All three get 0.50 USD. If Brand A converts well, raise only Brand A to 0.80 USD; then All products itself no longer carries a bid, because it is subdivided.

In Performance Max, the equivalent is a listing group, used to include or exclude product sets by attributes such as brand or custom labels [M]. Custom labels set in product data can create groups in both Shopping and Performance Max campaigns that use a Merchant Center data source [M]. Common mistake: expecting Performance Max Product Groups tab numbers to match the campaign, ad group and ads tabs; that tab reports only product-level data, so they can differ [M].

Sources: F1372, F1351, F1342, F1343, F1354, F1373, F1376, F1374, F1375, F1377, F1367, F1355, F1378, F1380, F1379, F1318, F1368, F1356, F1381

#### Monitoring and tuning
- Reports: scheduled product group report emails can run daily, weekly, or on the first day of the month [M]. A downloaded editable report can be used for bulk changes to product groups, bids, tracking templates and custom parameters [M]. Impression share, benchmark CTR (click-through rate, clicks divided by impressions) and benchmark CPC cannot be segmented by device or click type in the Product groups report [M].
- Channel reports: choose Predefined reports, then Shopping - Channel or Shopping - Channel exclusivity [M]. Channel exclusivity shows whether products sell locally, online or both [M]. Segmenting by click type shows 4 click types [M].
- Devices: to show ads only on desktop, set the mobile phones bid adjustment to Decrease by 100% in the Devices view [M]. Ads are not currently shown on wearable devices with no screen [M].
- Customer bidding: by default Shopping campaigns bid equally for new and existing customers [M].
- Overlap: overlapping campaigns can be avoided by excluding products [M]. Campaign priority needs adjusting only when the same product is advertised in multiple campaigns with the same targeting or feed label [M]. Auction insights show no data when impression share is below 10% [M].
- Reporting by cart data: purchase signal annotations can appear automatically on Shopping ads when item-level sales are reported through conversions with cart data and offers meet the privacy threshold and other criteria [M]. Cart-data metrics appear at Campaigns, Ad Groups and Products levels [M].
- Appearance can change during experiments (for example automatic image cropping) [M].
- 3D models: must be present in Merchant Center to appear on Shopping ads; they show only in Performance Max or Standard Shopping campaigns targeting those products; AR experiences are not yet supported by Shopping ads [M].

Sources: F1067, F1353, F1352, F1265, F1267, F1370, F1348, F1347, F1247, F1382, F1020, F1383, F1341, F1326, F1366, F1300, F1301, F1302

### 2.10 Performance Max for retail

#### What it is and how the product feed drives it
[**Performance Max**](14-glossary.md#performance-max) is a campaign type in which you give Google Ads a goal, a daily budget and creative assets, and Google's automation chooses where each ad runs and which bid to place. The help pages describe it running across several Google channels, including Shopping ads, YouTube, Discover, Gmail and Maps [M]. A retailer connects the product catalogue by attaching a Merchant Center feed (the [**product feed**](14-glossary.md#product-feed) stored in [**Merchant Center**](14-glossary.md#merchant-center)) to the campaign. With a feed attached, the campaign can serve Shopping ads built from your products [M]. Without a feed, an asset group (the bundle of images, text and videos for one theme) must reach a minimum number of assets before it can be published, and each asset type has a maximum [M].

Why the feed matters: the products in the feed are the only things the campaign can sell through Shopping ads, so a product missing from the feed (or disapproved there) cannot appear [I]. The help pages say to add products to the linked Merchant Center feed so the campaign has relevant products to show [M]. A Merchant Center feed can also be linked to a Google Ads account that runs no Shopping or Performance Max ads at all [M]. For retail, Google tells you to upload the product feed in Merchant Center, not in Google Ads, and to link the Google Ads and Merchant Center accounts [M].

Where this appears in the product: a campaign with a linked feed shows a **Product feeds** tab under its name in the campaign editor [M]. The **Prioritized products** filtering panel appears only when a feed is attached in the campaign settings [M].

What the feed also feeds:
- **Video.** By default, all products in the feed are shown with video ads unless you select specific products [M]. If you supply no video assets, Google's AI builds videos from your images, text and the Merchant Center product listings [M]. The Shorts image ad format picks 4 product images from the feed [M].
- **Images you edit.** Images edited in Google Ads are saved only to the Asset Library, not back into the product feed [M]. If you want the change in the feed, you must make it in the feed [I].
- **Sale prices.** Google suggests putting sale prices in the Merchant Center feed so promotional pricing shows in feed-based ads [M].
- **Automatic feed optimisations.** An advertiser can opt out of Merchant Center feed optimisations at any time by contacting the account manager or Google; requests are typically processed in 3 to 5 business days [M].

Shop-platform integrations: for Shopify, you must set up the Google & YouTube channel in Shopify before linking Performance Max campaigns; for BigCommerce, the campaign does not run until the Post Onboarding Stepper is completed [M]. Changes made to Performance Max campaigns in Shopify, WooCommerce, GoDaddy, BigCommerce or PrestaShop sync automatically with Google Ads, and changes in Google Ads sync back [M].

Sources: F1400, F1401, F1402, F1403, F1404, F1420, F1425, F1428, F1429, F1451, F1454, F1464, F1473, F1488, F1491, F1501, F1505, F1506, F1507, F1532, F1533, F1412, F1763

#### Choosing a goal: store goals and omnichannel goals
When you create a retail campaign you choose what it is optimised for. The help pages list the campaign objectives Sales, Leads, Website traffic, and Local store visits and promotions, or creating a campaign without goal guidance [M]. Depending on your aims you pick a Performance Max campaign for store goals or one for omnichannel goals [M]. Account goals are filled in automatically and you can remove or add to them in the campaign [M].

Rules specific to store goals (the version aimed at physical shops; see 2.11 for the local data they need):
- Do not add geographic or radius targets on top of the chosen store locations, and avoid applying geo targets by hand in the campaign settings after setup [M].
- With an omnichannel goal, local promotion assets do not serve if a Merchant Center feed is attached [M].
- Judge a store-goal campaign by comparing it with performance campaigns that use the same conversion action [M].

Sources: F1426, F1468, F1487, F1430, F1535, F1623, F1743, F1760

#### Bidding, budget and billing
Performance Max is billed on campaign performance, such as clicks or CPM (cost per thousand impressions) [M]. Its automated bidding strategies are Maximize Conversion value (with an optional [**target ROAS**](14-glossary.md#target-roas), the return on ad spend you want) and Maximize Conversions (with an optional target CPA, the cost per acquisition you accept) [M]. A required setup step is a daily budget and a campaign name [M]. For max-based strategies such as Maximize Conversions, the recommended daily budget is at least $100 USD [M]. A limited budget makes performance fluctuations more likely [M].

Worked example of a target ROAS [I]: a target ROAS of 400% means you ask for $4.00 of conversion value for every $1.00 spent. If the campaign spends $250 in a week, a 400% target asks for about $1,000 of conversion value that week. Lowering the target (for example to 300%) tells the system to accept cheaper-looking return, so it can bid more and spend more; the help pages warn that big changes like lowering target ROAS or pausing top ads can move spend to other channels [M].

In countries where the feature is in beta, retailers are advised to set a target ROAS to keep performance consistent while traffic ramps up; performance there may differ from non-beta countries, and participation may at first be limited to certain retailers [M].

For comparison, standard Shopping campaigns offer automated Target ROAS, Maximize Clicks and Maximize conversion value, plus the manual strategy Manual CPC [M].

Sources: F1406, F1410, F1418, F1408, F1427, F1520, F1521, F1560, F1561, F1787

#### Learning period and how long to wait
The system needs data before results settle. The help pages say a Performance Max campaign needs at least 15 conversions over 30 days for stable performance [M], and may need up to 2 weeks to learn, with fluctuation meanwhile [M]. Google recommends running a campaign at least 6 weeks and avoiding frequent setting changes early on [M]. Before judging results or changing targets, wait 1 to 2 complete conversion cycles (the time from first click to purchase) [M].

Worked example [I]: if your conversion rate is 2% of clicks, 15 conversions in 30 days needs about 750 clicks in 30 days (15 / 0.02), or about 25 clicks a day. If your account gets only 10 clicks a day, it will rarely reach the threshold and results will stay unstable.

Changes that can move performance: editing the bid strategy, budget, conversion goals, audiences, location, language or ad schedule [M]. Seasonality adjustments (a tool for telling bidding about a short sale) can only be used on campaigns that have run a while, because they need past conversion history [M]. After a promotion ends, no negative seasonality adjustment is needed [M]. For longer promotions or smaller expected changes in conversion rate, the help pages suggest manually adjusting ROAS or CPA targets instead [M]. Data Exclusions affect only the predicted conversion rate, not all automated bidding history [M].

Sources: F1407, F1439, F1441, F1431, F1432, F1409, F1433, F1739, F1742, F1540

#### Targeting controls: audiences, keywords, brands, URLs
- **Audience signals** are hints; ads may serve to people outside the audience you provide if Google's AI predicts it will help reach the goal [M].
- **Negative keywords.** Older help text says campaign-level negative keywords are not available for Performance Max. Current help pages say Performance Max supports campaign-level negative keywords and negative keyword lists, up to 10,000 per campaign, applying to Search and Shopping inventory [M]. Account-level negative keywords also block those queries in all other campaigns [M]. Campaign-level negatives can block your own branded queries as well as others inside the campaign [M].
- **Brand exclusions.** Retail advertisers with product feeds can apply brand exclusions to Search text ads only and keep branded Shopping ads [M].
- **URL exclusions.** You can list individual URLs so they are not served in ads; open the campaign's Settings from the gear icon in the campaigns table [M]. With a Merchant Center feed, an excluded homepage may still serve on some inventory, such as Shopping ads in Gmail [M]. With Final URL expansion on, a page feed only verifies indexing and does not restrict ads to its URLs [M].
- **Placements and content.** The campaign respects account-level and MCC-level (manager account) placement exclusions, and sensitive content categories can be excluded in the content suitability center [M].
- **Customer type.** New Customer Only mode targets only new customers, so Google suggests a separate campaign for repeat customers; it makes sense only when you have a budget set aside for acquiring new customers [M]. A beta, New Customer Acquisition with High Value optimisation, exists; ask the Google account team [M]. Customer retention for loyalty program members cannot be combined with New Customer Only or Retention Only in one campaign [M].
- Do not search for your own ad on Google, because it can affect the ad's performance [M].

Sources: F1440, F1448, F1449, F1450, F1451, F1457, F1458, F1459, F1466, F1467, F1470, F1484, F1465, F1434, F1435, F1436, F1511, F1523

#### Account structure and measurement
Keep the structure of a new campaign as simple as possible, and consolidate campaigns where you can so Google's AI has more data and history [M]. Prioritise conversion actions close to the final sale, but keep enough conversion volume to optimise on [M]. Performance Max optimises for marginal return on investment (the return on the next unit of spend), so the average ROI or CPA of one channel can mislead [M].

Worked example [I]: Channel A has returned $500 on $100 (average 5.0x), but its next $10 would return only $20 (marginal 2.0x). Channel B has an average of 3.0x, but its next $10 would return $30 (marginal 3.0x). The system moves the next dollars to B, even though A looks better on average.

Reports to read:
- **Asset reports.** After launch, review engagement metrics such as click-through rate to find top assets and replace weak ones [M]. The **Combinations** report on the Insights page shows how top assets are combined into creatives [M].
- **Channel performance report.** It is a beta: you apply through the account manager. After allowlisting, open the campaign, choose Insights and reports, then Channel performance, or open it from the Campaigns menu [M]. Data is available only from June 6, 2025 [M]. Filtering by Conversions shows only the conversions the campaign is optimised for [M]. Channel-level conversions per store cannot be seen; offline conversions for each store are summed into the Total conversion column [M]. Video ads with product offers on YouTube and Discover, and Gmail Merchant Center feed formats, are not yet in the product-data breakdown [M]. Third-party tracking filters must accept the placement codes m for Maps, gm for Gmail and dsc for Discover in place of the legacy x code [M].
- **Item-level product reports.** They cover only Shopping inventory, not every channel, so impression counts can differ from campaign-level reports, which is expected [M]. The report editor keeps showing attribute values (for example `custom_label_0`) that were served earlier but are no longer in the feed [M].
- **Conversion tag and item IDs.** Item IDs in the conversion tag's items array must match the `id` attribute in the feed exactly [M]. A product ID is at most 50 characters [M]. If you track cost of goods sold, the feed must correctly implement `cost_of_goods_sold` and matching product IDs; compare flagged item IDs against Merchant Center product IDs [M].

Sources: F1437, F1469, F1456, F1455, F1471, F1522, F1452, F1453, F1494, F1496, F1495, F1695, F1497, F1763, F1526, F1527, F1528, F1573, F1546, F1498, F1499

#### Assets, video and automation settings
Performance Max uses the account-level automated assets setting by default, and each campaign can override it [M]. To change image enhancements in an existing campaign, open the Asset optimization menu on the campaign's Settings page [M]. Google reports that campaigns with at least one video saw an average 12% conversion uplift, and that using horizontal, vertical and square videos gave 20% more YouTube conversions than horizontal alone [M]. These are Google's own reported averages, not a guarantee for your account [I]. Performance Max never generates the same asset twice, and you may use generated assets outside Google Ads, subject to policies and terms [M]. Campaigns must comply with all Google Ads policies [M].

Sources: F1492, F1493, F1462, F1463, F1460, F1461, F1411

#### Shopping campaigns versus Performance Max
To run both standard Shopping and Performance Max campaigns, product changes must be made in both [M]. Changes to product attributes in Merchant Center do not automatically update listing groups (the product subdivisions in a Shopping campaign) in Google Ads, so check them by hand [M]. Standard Shopping campaigns are best when you need specific budgets or inventory targets [M].

Bid diagnostics seen in Shopping reports: "low manual bids" means your bids were below your top competitors' over the last 30 days; "high target ROAS" and "low maximum CPC" mean the setting produced lower bids than top competitors over the last 30 days [M]. For low manual bids, Google suggests automated bidding or adding the product to a Performance Max campaign [M].

Experiments: an experiment divides part of an existing campaign's traffic into control and treatment arms instead of creating a new campaign, and if the Performance Max campaign is budget-limited you should raise its budget to help the experiment succeed [M]. Google's experiment help recommends running at least 4 to 6 weeks, longer when conversion delays are long, and waiting 1 to 2 conversion cycles; Performance Max pages say to let a campaign run at least 6 weeks [M]. Both are true in their scopes: one is advice for experiments, the other for campaign age.

Sources: F1539, F1417, F1700, F1413, F1414, F1415, F1416, F1482, F1483, F1441

### 2.11 Local inventory and pickup

#### What a local inventory ad is
A [**local inventory ad**](14-glossary.md#local-inventory-ad) is a Shopping ad that tells a shopper near a store that the product is in stock at that store. Precisely, it needs a product record plus store-level inventory that the merchant regularly sends to Google [M]. Local inventory ads require a Google Ads account [M]. Google reports (global data, July 2023 to July 2024) 21% more store visits and 9% more online conversions for retailers who use local inventory ads together with Shopping ads [M].

When the shopper is near the store, online-only and multichannel inventory show as a Shopping ad, while local-only inventory shows as a local inventory ad [M]. The click types Multichannel Local and Multichannel Online are no longer displayed but still appear in historical reports [M]. The `channel` attribute takes Local for physical stores or Online for e-commerce [M]. In reports you can segment by click type, channel or channel exclusivity; setting Channel to Local stores and Channel exclusivity to Single-channel limits a campaign to products sold only in local stores [M]. Product inventory can be split by channel and channel exclusivity with a different bid for each part [M].

The help pages say local inventory ads will soon run by default in Shopping campaigns, and advertisers who want separate online and local budgets should review campaign settings and update inventory filters before August 2026 [M]. As of December 2026 no help page found describes the resulting state; see "What is not known".

Sources: F1692, F1629, F1715, F1716, F1717, F1718, F1719, F1721, F1682, F1714, F1710

#### Availability: countries and add-ons
Google says it is working with retailers that have physical stores in a listed set of countries for local inventory ads and free local listings; the list on the page ends with Vietnam, Zambia, Zimbabwe, the UK and the US, and store visit measurement is available only in the countries on that page [M]. Free local listings (unpaid placements) cover the countries listed, including the UK, the US and Vietnam [M]. Eligible retailers in the UK, Ireland, the US and Canada can use the local inventory app to add in-store products to Google for free [M].

To switch on the programs: open Settings, then Add-ons, then the Your add-ons tab, and select the Free local listings or Local inventory ads card [M]. Deleting the last country removes the add-on, and you must enable it again [M]. A review for specific programs, such as free listings, can take several weeks at first [M]. Google disapproves products and accounts that do not follow the local inventory ads and free local listings policies [M]. Merchants in Germany, Austria or Switzerland must provide an impressum page (a legal-notice page) [M].

Sources: F1624, F1625, F1626, F1627, F1628, F1680, F1681, F1666, F1839, F1694, F1689

#### Store data and store codes
A **store code** is the short ID you give each shop. It ties together your product data, your store data and your Google Business Profile locations. The rules:
- `store_code` in the store data source must match the store code in the primary product data source [M], and must exactly match the store codes of the linked Business Profile locations [M]. It is at most 60 characters in the local Shopping product parameter [M]. A store code is needed for in-store fulfilment but not for online offers [M].
- Store data source column headers must match the listed attribute names exactly [M]. A file can have at most 10,000 rows, and the information expires after 90 days [M]. Worked example [I]: a chain of 12,500 shops is over the single-file limit, and a store entered on day 1 needs refreshing before day 90. No help page found says how to split a larger chain.
- `store_address` must be the full street address including the country, and must be unique [M]. A store code whose address was already processed is discarded [M]. Each affected store needs a unique combination of address, name and phone number [M].
- Provide the optional store fields so your data matches Google Maps and the locations validate [M]. After submission the data goes through manual and AI-powered checks on store codes and addresses [M]. The download icon in the store data source gives a CSV of all affected stores [M].

Sources: F1583, F1584, F1585, F1586, F1587, F1588, F1504, F1592, F1697, F1698, F1705, F1723, F1735, F1736

#### Inventory data, product pages and verification
Merchants who show in-store availability must regularly give Google inventory for each store [M]. Google checks your online store regularly and automatically adds any in-store availability it finds to Merchant Center [M]. When it detects in-store availability on a product page, it selects the "product pages with in-store availability" option for you [M]. The product page step is required for merchants who know their physical store inventory [M]. Merchants whose product pages do not show store stock must submit an inventory verification contact; the Request inventory verification button is enabled only within 48 hours after the contact name and email are verified [M]. Google checks the integration in production before enabling inventory there [M]. Local inventory ads need one of three landing-page setups implemented correctly [M]. Some products need legal disclaimers, warnings or disclosures under local consumer law [M].

To find problems, filter the Products > Needs Attention page by Marketing methods > Local inventory ads [M].

Sources: F1682, F1693, F1686, F1684, F1690, F1691, F1704, F1703, F1701, F1702

#### Pickup options
A pickup option lets a shopper reserve or buy online and collect in a store. The help pages describe two designs.

**Pickup today** needs the pickup method and the turnaround time (the **pickup SLA**, the promised time between order and readiness) in inventory data, and the turnaround must be shown clearly on product pages or at checkout [M].

**Pickup later** is for orders collected after a delay. Google shows it by default in the linked Business Profile business group [M]. It is available with local inventory ads in all supported countries [M], and with free local listings in the countries listed on the page [M]. Setup details:
1. Activate the local inventory ads or free local listings add-on; enabling pickup also needs the Advanced data source management add-on [M].
2. Meet the website requirements, on desktop, mobile and tablet: the customer can select the store for pickup and purchase or reserve for pickup; the date of availability is clear; any extra pickup charge is shown (for example at checkout); a notification (email or SMS) is sent when the order is ready [M]. Google recommends guest checkout and not requiring an address before options are shown [M].
3. Provide the `pickup SLA` attribute. Since September 1, 2024 only the Pickup SLA attribute is needed for pickup setup [M]. Allowed values: next_day, 2-day through 6-day, and multi-week; "same day" must not be used [M]. Multi-week shows a fixed Store pick-up annotation on the ad [M]. You can give only one maximum SLA for all stores [M].
4. Wait: selected offers may take 24 to 48 hours on average to appear as local inventory ads [M]. A pickup later page review in "under review" status can take up to one week; "request review" means Google rejected the URL, which you must update and resubmit [M].

Worked example [I]: SLA is 2-day, the customer orders Thursday, so it would be ready Saturday. If the shop is closed Saturday and Sunday, Google shows the next available pickup day, Monday [M].

Eligibility limits: products out of stock in the primary data source are not eligible [M]; products that cannot ship to all stores in the linked business group are not eligible for Shopping ads pickup later [M]. Pickup later for Shopping ads does not show real in-store stock; local inventory ads do that [M]. Pickup later attributes are not supported when the channel is online [M]. Google creates inventory entries for each product at each store in the linked group [M]. The local inventory insert API can also submit pickup SLA and pickup method [M]. Quotas fit most retailers; if you exceed the automatically generated limit, some products will not create pickup later inventory even when attributes are sent, and Google support contacts the advertiser [M]. Moving to in-store inventory data later requires both quantity and availability [M]. You must be able to fulfil pickup orders even when the item is not physically in stock at that store, and to identify which stores can fulfil online orders [M]. Put local inventory ads products in a separate campaign that uses the feed label of the copied product data [M].

Sources: F1632, F1633, F1635, F1636, F1637, F1638, F1639, F1640, F1641, F1642, F1643, F1644, F1645, F1646, F1647, F1648, F1649, F1650, F1651, F1652, F1653, F1654, F1655, F1657, F1658, F1659, F1660, F1661, F1662, F1663, F1664, F1665, F1667, F1668, F1630, F1631, F1687, F1688, F1683

#### Campaign settings and goals for local
- A Local Inventory campaign needs its Local Inventory ads setting enabled [M]. To promote local inventory, finish local inventory ads implementation first [M]. If the campaign inventory filter excludes a product, update the filter [M]. Adding a local product data feed automatically enables local inventory ads in the campaigns [M]. Performance Max with store goals can optimise for local inventory ads and local formats [M]; since November 6, 2025 such campaigns automatically use existing assets to optimise for store visits, store sales or local action directions [M].
- Store visits campaigns need an active account that is eligible for store visits [M]; accounts not eligible can optimise for local actions (contacts and direction clicks) [M]. Store sales campaigns need an account allowlisted for store sales improvements, also eligible for visits and sales; not every account qualifies [M]. Recommended minimums: 10 business locations for store visits or sales, 5 for local actions [M]. Requirements apply at account level [M].
- Set a conversion value per goal. Worked example [I]: with store visits at $25 and calls at $10, 40 visits and 30 calls add up to 40 x 25 + 30 x 10 = $1,300 of value [M for the values]. Smart Bidding adjusts bids by time of day, device, query and location [M]. For both local and online success, use Target ROAS with store visits [M]. Conversion value rules can set higher or lower values for store visits and store sales [M].
- Reporting: store sales reporting is only at campaign level; store visits and local actions are per location [M]. Store sales and store visit reporting is not available for Shorts ads [M]. Local promotion saves are not reported at store level [M]. A click to a Google-hosted storefront counts as an engagement [M]. Under restricted data processing, Google disables third-party ad tracker callouts for users in applicable U.S. states [M].
- A product can also be directed to or away from ads surfaces with included/excluded destination values, which include Local_inventory_ads and Free_local_listings [M].

Sources: F1722, F1720, F1594, F1610, F1612, F1699, F1600, F1601, F1602, F1603, F1604, F1605, F1607, F1606, F1712, F1713, F1822, F1834, F1608, F1609, F1679, F1678, F1732, F1731, F1725

### 2.12 Promotions

The word "promotion" is used for four different things in Google's help pages. Keep them apart: product promotions in Merchant Center, promotion assets in Google Ads, local promotion assets, and Google Ads promotions (ad credit for new advertisers).

#### Product promotions in Merchant Center
A [**promotion**](14-glossary.md#promotion) is an offer such as a discount, a free gift or free shipping attached to products so it shows on Shopping ads. Promotions such as discounts, free gifts and shipping offers can be added to products in the feed used by Performance Max [M]. Adding promotions to Shopping ads is free, but normal cost-per-click charges still apply [M]. In some countries `promotion_id` is required, and one product can carry up to 10 promotion IDs [M]. Sale prices must meet historical pricing requirements, and new promotions can take 24 to 48 hours to become eligible [M]. Google decides dynamically which promotion annotations show, so they are not guaranteed [M]. The `minimum price` attribute sets the lowest price for automated discounts or dynamic promotions [M].

Measuring: in Google Ads, the Click type segment reports impressions from the Special offer link and clicks to the Shop button; measure CTR at campaign level to capture the effect of the special offer annotation [M].

Sources: F1754, F1798, F1805, F1806, F1790, F1791, F1803, F1792, F1793

#### Promotion assets in Google Ads
Promotion assets highlight sales and promotions in Search ads, and are also available for Performance Max [M]. They have start and end dates [M]. They are powered by Google AI, which optimises when and how they appear in Display and YouTube formats [M]. The Promotion type options are monetary discount, percent discount, up to monetary discount and up to percent discount [M]. Promotion text is not meant to run longer than about 6 months [M]. For responsive display ads, add promotion text via More options > Dynamic ad options; this is recommended for seasonal promotions [M]. Google recommends making a seasonal promotion a separate new campaign so it gets its own budget [M].

Sources: F1753, F1421, F1738, F1438, F1611, F1789, F1711, F1796, F1788

#### Local promotion assets
Local promotion assets serve only on Performance Max campaigns that have an offline conversion goal, and can be used in all regions [M]. Accepted code formats: QR code, Barcode or alphanumeric [M]. Reporting is in the Assets view, only at campaign level, and saves appear in the conversion column as Business Profile - Save Coupon [M]. With an omnichannel goal, these assets do not serve if a feed is attached [M].

Sources: F1755, F1756, F1757, F1758, F1759, F1487

#### Google Ads promotions (ad credit), not product promotions
Google also gives advertisers spend-and-get credit offers. Examples shown on the help page: spend $500 in the first 60 days and get $500 credit; spend $1,400 and get $980; spend $12,000 and get $6,000 [M]. Credit as a share of spend [I]: 100%, 70% and 50% respectively (500/500, 980/1,400, 6,000/12,000). Rules:
- A new advertiser promotion needs an account less than 14 days old at redemption and a valid payment method; spend is typically to be completed within 60 days [M].
- After you redeem (review the terms, select Redeem), spend progress is shown under Billing > Promotions, updated every few hours [M]. Statuses: "currently earning" (spend not yet met), "processing" (met, eligibility being checked), "expired" (expired before spend was met); a promotion is invalidated if offer requirements are not met [M].
- Credit can take up to 42 days after all requirements are met; if it has not appeared after 42 days, contact support [M].
- A client account is eligible only if it has no other promotions applied [M]. Selecting a promotion for another account resets one chosen but unapplied [M].
- Promotional offers via Partners: only for Partners and Premier Partners; the manager must have offers toggled on, the account is billed in a country where offers exist, and the advertiser is new to Google Ads [M]. Linked accounts get no notification, so the manager must tell them [M]. There is no limit to the number of Partners promotions a manager can receive [M].

Sources: F1671, F1673, F1677, F1749, F1750, F1751, F1752, F1766, F1767, F1768, F1769, F1770, F1771, F1772, F1773, F1786, F1800, F1801, F1807, F1808, F1810, F1476

### 2.13 Ratings and reviews

#### Product ratings on Shopping ads
A [**product rating**](14-glossary.md#product-rating) is the average star score customers gave a product, shown on the Shopping ad with the number of reviews behind it. In eligible countries, ratings use a 5-star scale plus a count of total reviews [M]. A product shows a rating only when it has at least 3 reviews [M]. Worked example [I]: a product with reviews of 5, 4 and 4 stars has 3 reviews and an average of 13 / 3 = about 4.3 stars, and is eligible; a product with only 2 reviews shows no rating.

Where the reviews come from: retailers can enable Google Customer Reviews (a Google survey sent after purchase) at no charge [M]. Its survey ratings count toward seller ratings eligibility and, optionally, toward product ratings eligibility [M].

Sources: F1835, F1836, F1837, F1838

#### Multi-seller accounts
If one account holds several sellers, `external_seller_id` is required, is 1 to 50 characters and must be unique per seller. Keep it unchanged when updating, and use the same value for a seller across countries and languages [M].

Sources: F1845, F1846, F1847, F1848

### 2.14 Dynamic remarketing

#### What dynamic remarketing is and where it runs
**Remarketing** means showing ads to people who already visited your website or app. [**Dynamic remarketing**](14-glossary.md#dynamic-remarketing) goes one step further: instead of one fixed ad for everyone on the list, the ad is assembled from your product or service catalogue so that each person sees the specific items they looked at, or related ones. The pieces that make this possible are (1) a tag on your site that reports what each visitor did and which item they did it to, (2) a catalogue of items (a product feed) that holds the picture, name and price of each item, and (3) a rule that matches the item identifier from the tag to the same identifier in the catalogue. Everything below is a detail of one of those three pieces. [I]

Where it runs, as of December 2026:

| Campaign type | How dynamic remarketing is used |
|---|---|
| Display | Set up explicitly; the site must already be tagged for dynamic remarketing before you add it to a campaign. [M] |
| Performance Max | Turns on automatically when the site is tagged for it. [M] |
| App | Supported through a separate app setup (see "Dynamic remarketing for apps" below). [M] |

Google's help pages state that dynamic remarketing works only with Display, Performance Max and App campaigns. [M] Search and standard Shopping campaigns are not on that list. A product feed is required for dynamic remarketing campaigns. [M] Setting it up in Google Ads requires product data submitted to Merchant Center and linked Google Ads and Merchant Center accounts. [M] In countries that have no Shopping ads, Merchant Center cannot be used to create dynamic remarketing campaigns. [M]

Two consequences follow. First, a product can be allowed in Shopping ads but not in dynamic remarketing, or the reverse, because each has its own policy review. [M] Second, Merchant Center custom labels do not work for dynamic remarketing, so you cannot use a custom label to split the catalogue in a dynamic remarketing campaign. [M] The campaign settings instead let you match on a feed label, and you can enter several feed label values separated by commas to match more than one label. [M]

If you are running Performance Max in a country where it was still in beta and you already have a Display remarketing campaign, Google says to keep the Display campaign active. The two run in parallel while traffic in the beta country ramps up. [M]

Sources: F1950, F1972, F1973, F1976, F1979, F1982, F1987, F1988, F1959, F1990, F1991, F2009

#### The tag: events, parameters and item IDs
Remarketing needs a tag on all pages of the website. [M] Shoppers who visit the site are added to the remarketing list through the tag. [M] Dynamic remarketing requires the Google tag installed on your site. [M] (Older help pages call this the global site tag, and say Google uses its tracking to pick the best audiences in Display targeting. [M]) Google recommends using Google Tag Manager to tag the entire site so remarketing lists can be created. [M] The tag must not be linked to personally identifiable or sensitive information. [M]

The tag reports **events**: named actions such as viewing an item or buying. An event snippet passes two arguments that must be filled in for the type of event measured. [M] Use one of the recommended event names for dynamic remarketing: `view_search_results`, `view_item_list`, `view_item`, `add_to_cart` or `purchase`. [M]

Every dynamic remarketing event must include an `items` parameter holding one or more item objects, so pass at least one item object in every event call. [M] The `item_id` parameter must be in every remarketing event and populated dynamically with the right value for the page. [M] The `value` parameter is optional and gives the total value of the products or services. [M] Parameter values must use valid unicode characters only, with no control, function or private-area characters. [M]

**Item ID**: the identifier that links what the tag saw to the catalogue row. Item IDs can be any mix of letters and digits, must be unique, and must match the values from the Google tag. [M] The ID sent by the website or app must match an ID in the product feed exactly. [M] The same product keeps the same ID across countries and languages. [M] The business type of a dynamic remarketing event is set automatically and cannot be chosen by hand. [M]

**Feed keys** are combinations of event parameters that Google Ads uses to choose feed items for responsive display ads. [M] In practice the item ID from the event is the main key that picks the row. [I]

Worked example of a correct purchase event. A shopper buys two units of a product whose feed ID is `SKU-1042`. The event is `purchase`, `items` holds one object with `item_id` = `SKU-1042`, and `value` is 59.80 (2 x 29.90) with the currency set. The currency in event settings must be a 3-letter ISO 4217 code such as USD, and sending a `transaction_id` helps avoid duplicate purchase events. [M] [I]

Common mistakes:
- Putting a fixed `item_id` in a page template so every page reports the same value. The ID must be filled in dynamically per page. [M]
- Sending IDs that differ in letter case or format from the feed (for example a page ID of `1042` against a feed ID of `SKU-1042`); the match must be exact. [M] [I]
- Tagging only the purchase step. Without `view_item` or `view_item_list` events, dynamic remarketing cannot work optimally. [M]
- Leaving products out of the active pool: filters, inventory filters or custom labels on a product feed can exclude products from the campaign pool. [M]

Sources: F1974, F1975, F1993, F1980, F2012, F1977, F1994, F1998, F1995, F1997, F1936, F1996, F1999, F1962, F2222, F1986, F2000, F1969, F1872, F1873, F1934, F2223

#### Checking tag health in Google Ads
Google's help pages give two health checks, both in Data Manager (the Google Ads area where you manage data sources). [M]

1. **Remarketing key match rate.** A match rate below 30% signals a dynamic remarketing setup problem. [M] Worked example: if the tag sent 1,000 events in a week and 250 carried an item ID that exists in the feed, the rate is 250 / 1,000 = 25%, below the 30% line, so the IDs are probably mismatched. [I]
2. **Event funnel shape.** If view events are fewer than `add_to_cart` or `purchase` events, tagging is incomplete. [M] A shopper cannot add to cart without viewing, so 800 `view_item` events against 1,000 `add_to_cart` events means some product pages are not firing the view event. [I]

Items that do not receive enough Google tag hits stay pending review, so the tag has to be implemented correctly. [M] Products with many tag visits are reviewed first, and low-traffic products can take longer. [M]

To test a purchase, place a test order and open DebugView (the Google Analytics real-time event inspector). Open a purchase event and check that the cart parameters appear in the panel. [M] For app conversions, enable Debug mode on the test device and check the purchase parameters. [M] During a web test purchase, keep Chrome Developer Tools open so the tag assistant captures the full data flow. [M] A successful test order proves the tags fire for that one transaction only, not for all transactions. [M]

Sources: F1933, F1935, F1966, F1967, F1911, F1912, F1913, F1914

#### Configuring the tag in Google Tag Manager
Google Tag Manager is the tool most sites use to deploy the tag without editing code. Help pages describe two reusable variable types. [M]

- **Google tag configuration settings variable.** Create it under Variable Configuration, then pick it from the dropdown in each Google tag that should share it. To change an inherited parameter for one tag only, click Edit on that parameter. If no predefined parameter fits you can type a custom parameter name. [M] `cookie_path` defaults to `/` and sets the subpath where the tag's cookie is stored. [M] To send events to a group, the event tag's `send_to` parameter must be set. [M] Setting `send_page_view` to false stops the default snippet from sending a `page_view` event (default is true), but does not stop enhanced measurement from sending `page_view` on history changes. [M]
- **Google Tag: Event Settings variable.** One such variable can be reused across several Google tags and GA4 Event tags. Parameters are undefined by default, except `language`, which defaults to `navigator.language`. Click Show inherited settings on a tag to see which parameters came from the variable. To opt out of user-defined data collection entirely, use the Google tag setting. [M]

Sources: F1861, F1862, F1863, F1864, F1865, F1866, F1867, F1868, F1869, F1870, F1871, F1874, F1875, F1876

#### Shopify stores
If you already measure with Shopify, Google says to install the Google & YouTube app before reimplementing your Google tags. [M] The app must be set up before Performance Max campaigns can be integrated with Shopify. [M] Creating a Shopify Performance Max campaign adds some conversion actions and sets up conversion tracking automatically. [M] Using the Shopify integration with Data Manager requires tagging and conversion events set up in the app. [M] If you do not finish all setup steps you cannot reach the app settings to change them. [M] Later, the Settings tab, Customer event settings, has a Manage button to edit conversion events. [M] Enhanced conversions (conversion tracking that uses hashed first-party data to match sales more exactly) can be turned on when the account is first connected, or afterward under Google Ads settings in the app's Settings tab. [M]

Sources: F1859, F1860, F1877, F1878, F1879, F1880, F1881, F1882

#### The dynamic ad feed (for Display and custom business types)
When you cannot or do not want to use a Merchant Center product feed, Google Ads has its own **dynamic ad feed**: a spreadsheet of items for a chosen business type (for example retail, travel or "Other"). [M] [I]

Facts that decide how you build it:
- File types: `.csv`, `.tsv`, `.xls` or `.xlsx`. [M]
- Create it with the plus button in Data feeds (or in Business data), choose Dynamic ad feed, then select the business type. [M]
- The feed type must match the business type chosen for the campaign. [M] A feed can only be swapped for another feed of the same business type, before or after setup. [M]
- The Other (custom) business type shows ads with product or service descriptions and prices. [M] A site that cannot set up a Merchant Center feed may use the custom type. [M]
- Final URL and Destination URL must be on the same domain as your website and begin with `http://` or `https://`. [M] A row cannot use both a final URL and a destination URL; Final URL is recommended. [M]
- A tracking template (see 2.15) can be added to item URLs, and custom parameters allow up to 3 key:value pairs, each key and value at most 16 characters or 200 bytes. [M]
- For travel, the origin is optional, and the destination and origin combination must be unique across all feeds in the account. [M]
- Item IDs are unique and must match the tag values. [M]

Approval: before the data feed policy review starts, the campaign needs an active account with correct billing, an active ad group, enabled responsive ads and an active feed linked to it. [M]

Sources: F1948, F1957, F1958, F1968, F1971, F1981, F1984, F2001, F2070, F2101, F2071, F2072, F2002, F1962, F1965

#### Responsive display ads for dynamic remarketing
Dynamic remarketing on Display uses **responsive display ads** (ads that Google assembles from your uploaded parts). To create one you provide headlines, descriptions, images and logos; click the plus icon and choose Responsive display ad. [M]

| Part | Rule |
|---|---|
| Images | Required; more images help Google optimize. Up to 15 marketing images. [M] |
| Logos | Optional but recommended. Up to 5 logos. [M] |
| Short headline | 30 characters or fewer; 1 to 5 headlines. [M] |
| Long headline | 90 characters or fewer. [M] |
| Promotional text | If included, shown as the first line of the ad. [M] |

A custom dynamic ad creative's business type must match the campaign's business type. [M] Suggested responsive display ads added to dynamic campaigns stay paused until you review and enable them. [M] Existing standard dynamic ads become read-only in Google Ads but keep serving unless you pause them. [M] Write ads in the languages selected in the campaign's language targeting. [M]

Sources: F1890, F1970, F1852, F1951, F1853, F1952, F1953, F1851, F1956, F1954, F1963, F1955, F1964, F2013

#### Setup and settings that affect results
Google's recommendations for a remarketing campaign, as of December 2026: use Target CPA bidding to maximize conversions, and remove language, location and placement exclusions. [M] Targeting optimization is automatic and can show ads to people beyond your remarketing list across the Display Network. [M] Remarketing lists can also be built from YouTube audiences and video views, and from Shorts viewers for both organic and ad content. [M]

Reporting limit: Google Ads does not report dynamic remarketing at item level, so item-level tracking needs your own tracking system. [M]

Sources: F2010, F2011, F1992, F2021, F1919, F1978

#### Dynamic remarketing for apps
For a mobile app, dynamic remarketing shows an app's items to people who used it. [I] Requirements and rules:
- In-app conversion tracking must be enabled. [M]
- To track app events you identify the events and install either the Firebase SDK or a third-party SDK. [M]
- A strong app install base is recommended so it can scale. [M] Users who do not have the app installed are sent to your website. [M]
- An existing dynamic remarketing for web feed and campaign can be reused. [M]
- Links that support browser redirects are not currently supported. [M] Google recommends Android app links and iOS universal links so the device decides between browser and app. [M]
- Provide the iOS App Store ID so the app can be identified and its installation checked. [M] The iOS App Store ID must be an integer and requires an iOS app link; an iOS app path in turn requires the store ID. [M]
- The Android App Link must have the form `android-app://{package_id}/{scheme}/{host_path}`. [M]
- With no deep link, the Final URL must be the app-store page URL of the app or a website page URL. [M]
- Tracking: Google Ads uses the app URI from the feed and ignores the tracking template, so tracking parameters go directly into the app URI, and only unencoded ValueTrack parameters work there. [M]

Sources: F1949, F2007, F2004, F2005, F2006, F2014, F2015, F2016, F1960, F1961, F2023, F2024, F2109, F2068, F2069, F2093, F2094

### 2.15 Tracking templates and ValueTrack

#### What they are and why they exist
When someone clicks your ad, you often want to know where the click came from (which campaign, which keyword, which device) or route it through a measurement service before it reaches your page. A [**tracking template**](14-glossary.md#tracking-template) is a URL pattern, set in Google Ads, that wraps your landing page address with extra parameters or a redirect. [**ValueTrack**](14-glossary.md#valuetrack) parameters are placeholders in curly brackets, such as `{lpurl}`, that Google replaces with real values when the ad is clicked. [I] A template may include ValueTrack parameters, custom parameters or tracking redirects for the item URL. [M]

The landing page address itself is the **Final URL**. A tracking template must include a ValueTrack parameter that inserts the final URL (at account, campaign or ad group level); without one the landing page URL breaks. [M] Dynamic Search Ads and auto-targets require final-URL ValueTrack parameters at all levels. [M]

Parallel tracking, which loads your landing page while the click-measurement redirect happens in the background, is the only click measurement method for all Google Ads accounts. [M]

Sources: F2071, F2074, F2075, F2076, F2089

#### Writing a template correctly
Rules from Google's help pages:

1. Multiple ValueTrack parameters in one URL are joined with an ampersand (`&`). [M]
2. If a ValueTrack parameter sits next to other URL parameters, add the right separator after it; for example a `?` after `{lpurl}` at the start of the template. [M]
3. The `lpurl` parameter is escaped (special characters encoded) unless it is placed at the beginning of the template. [M]
4. If the final URL already has a question mark, Google Ads replaces the template's question mark with an ampersand. [M]
5. The `ignore` parameter works only in the final URL or final mobile URL, and cannot sit inside other ValueTrack parameters. [M]
6. Spaces in tracking URLs break the URL and stop tracking. [M]
7. ValueTrack IDs are 64-bit. [M]
8. Final URL and tracking template should match the destination URL unless you follow Google's URL upgrade steps. [M]

Worked example [I]. Final URL `https://example.com/shoes?color=red`. Template `{lpurl}?src=google`. Rule 4 means the click goes to `https://example.com/shoes?color=red&src=google`, not a URL with two question marks. With `lpurl` at the start it is left unescaped, so the slashes and colon in the address survive.

Custom parameters allow up to 3 key:value pairs, each key and value at most 16 characters or 200 bytes. [M]

Common mistakes: template with no URL insertion parameter (landing page breaks); spaces in the URL; putting `ignore` inside another ValueTrack parameter; and using parameters a campaign type does not support. Demand Gen ads do not support the placement, target, keyword, ifsearch, ifcontent, network or targetid parameters. [M]

Sources: F2079, F2084, F2082, F2083, F2080, F2081, F2078, F2077, F2100, F2072, F2085, F2074, F2075

#### Where to set a template, and which level wins
- Templates can be set at account, campaign or ad group level, and on sitelinks (Edit, then expand Sitelink URL options). [M]
- To see them in a table, open Modify columns, expand Attributes and select Tracking template. [M]
- Travel: URL templates set in Hotel Center or Actions Center define the landing page after a click on a travel ad or free booking link. [M] In travel Search campaigns, templates and custom parameters are set at ad group level, unlike Hotel campaigns where they are set on hotel groups. [M]
- Performance Max: a template set at ad group or product group level is automatically removed. [M]
- Product feed: for store-specific product pages the data must include `link_template` with the `{store_code}` ValueTrack parameter. [M]
- Vehicle ads: `link`, `link_template` and `mobile_link` URLs must start with `http://` or `https://`. [M]
- Local inventory: tracking templates through ValueTrack can no longer be used on Google-hosted local storefronts. [M]

Third-party click measurement: with an approved provider, templates also apply to ad interactions on Google-hosted pages; with an unapproved provider they apply only to clicks to your site. [M] (dated 2019-12-26) To measure only clicks, any provider can be used. [M] The approved-provider list covers ad interaction events, not clicks. [M]

Sources: F2090, F2091, F2045, F2066, F2053, F2057, F2035, F2095, F2096, F2097, F2098, F2017

#### Travel conditionals
Hotel Center templates support extra conditions. `GOOGLE-ADS-CLICK-SOURCE` is replaced at serving time with a value matching the travel product clicked. [M] Add `IF-AD-CLICK` to track clicks from any ad source, `IF-HOTEL-CAMPAIGN` for Paid Booking Links and Travel Promotion Ads, and `IF-PROMOTED` for Travel Promotion Ads. [M] Several conditionals can be combined, and the result depends on their order and combination. [M] Demand Gen Travel clicks send the click-source value `dg`. [M]

Sources: F2046, F2047, F2048, F2049, F2050, F2171

#### Final URL expansion, text customization and AI Max
**Final URL expansion** lets Google send a click to a more relevant landing page from your site based on the search query, rather than only the Final URL you gave. [M] Text customization uses landing page content to create new Search text assets automatically. [M]

| Setting | Effect |
|---|---|
| Text customization off | Search ads are served only to the Final URL. [M] |
| Text customization on | Ads may serve to URLs beyond the provided Final URL domain. [M] |
| Final URL expansion off | Serving on Search is limited. [M] |
| Store-goal-only campaigns | Final URL expansion is not available. [M] |

Google recommends keeping final URL expansion on to find new search words that lead to sales, and turning on text customization and expansion in AI Max for Search and Performance Max. [M] In Performance Max, a campaign's Final URL cannot be removed by URL expansion exclusions and still serves. [M] Each exclusion URL must have no trailing spaces or hidden characters or it will not apply, and spaces inside a URL Contains rule split it into several phrases. [M] AI Max exclusions need both text customization and final URL expansion on. [M] A campaign can join a Performance Max experiment only if it is active, in no other experiment, and has Final URL text customization turned off; experiments can exclude URLs. [M]

Template interaction with AI Max: if a campaign uses a tracking template, verify AI Max dynamic landing pages work before enabling it. [M] Use the plain `lpurl` tag when you have no tracking parameters; a static tracking URL without `lpurl` can send users to the static URL instead of the dynamic page, and non-standard `lpurl` forms can cause 404 errors. [M]

Field size notes for expansion: Final URL maximum 2,048 characters; the display URL path allows 2 parts of 15 characters each. [M] A Final URL is required, and a final mobile URL, when used, must be the mobile-optimized version. [M] An "Action required" status means an invalid URL was submitted and must be corrected and saved. [M] A final URL for an app promotion asset must be the app's Google Play or App Store link. [M]

Sources: F2031, F2032, F2042, F2025, F2026, F2058, F2038, F2039, F2064, F2063, F2065, F2051, F2052, F2086, F2087, F2088, F1985, F2055, F2056, F2060, F2061, F2062, F2043, F2036, F2067

#### Conversion tracking and tracking links
Without active conversion tracking Google Ads may limit campaign spend. [M] Turning it off can severely hurt performance unless conversions are set up manually. [M] It is required if you use a YouTube store or Google Analytics, so deactivate them in Settings before removing it; you can opt back in at any time. [M] You can give all conversions the same value or each its own. [M] Enhanced conversions make tracking more exact and allow stronger bidding strategies; for leads they use consented first-party data instead of third-party cookies. [M]

Masthead (a reserved YouTube home-page ad format [I]) tracking: a Final URL is required with a call-to-action button, all creatives share the Final URL domain, impression pixels must start with `https://`, and third-party redirects and pixels are accepted only from certified vendors. [M] The click-tracking URL should be cache-busted and redirect to the Final URL set in the Preview Tool. [M]

Sources: F2037, F2027, F2028, F2029, F2030, F2033, F2034, F2040, F2103, F2104, F2105, F2106, F2107

### 2.16 Feeds for Demand Gen, video and app

#### The idea
A Merchant Center product feed (see earlier sections) is not only for Shopping ads. Google lets several other campaign types read the same catalogue so their ads can show real products with prices. This section lists, per campaign type, what the feed adds, what it requires and what Google reports. All performance figures below are Google's own statements about averages, not guarantees, and they come from different pages with different baselines. [M] [I]

| Campaign type | Feed use | Key condition |
|---|---|---|
| Video (action, reach, view) | At least 4 product images shown below the video ad | Feed must exist in Merchant Center first [M] |
| Demand Gen | Product carousel and virtual storefront in image or video ads | One feed label per campaign [M] |
| App | Product feeds on YouTube Shorts, YouTube In-feed and mobile Display banners | Eligible accounts only [M] |
| Performance Max | Dynamic product ads across channels | Tag also triggers dynamic remarketing [M] |

Sources: F2110, F2111, F2135, F2136, F2137, F2139, F2127, F1982

#### Video campaigns with a product feed
- A product feed must be set up in Merchant Center before it can be used in Video campaigns. [M]
- At least 4 product images show below a video ad when a feed is added. [M]
- In an ad group you can choose specific products to show. [M]
- Every ad in a campaign using a feed needs a call-to-action. [M]
- Google Ads Editor currently cannot add feeds to Video campaigns. [M]
- Not every ad shows products; some ads may serve without them. With a Leads goal, lead form assets show first. [M]
- The feed cannot be changed after the campaign is saved, so pick the right one first. [M]
- If a feed is paused in a Demand Gen or Video campaign, turn product feeds on again in the campaign settings to show products. [M]
- Including Google video partners can increase reach. [M]
- Google reports advertisers adding feeds to Video action campaigns average over 60% more conversions at lower cost, and warns not to compare feed performance against all campaign traffic, since much of that traffic is not eligible for feeds. [M]

Worked example [I]: a campaign averaging 100 conversions a month before the feed would, if it matched Google's average, reach just over 160. The caution above means the right comparison is feed-eligible traffic only, not the whole campaign.

Video basics from the same pages: a call-to-action button is set by entering text in the Call-to-action field. [M] Auto end screens are generated from campaign information and show for a few seconds at the end of the ad. [M] A YouTube end screen needs a video at least 25 seconds long. [M] A campaign can show 2 to 5 related videos below the ad, on the YouTube mobile app. [M] The YouTube video must be Public or Unlisted to run. [M] Video assets of 12 seconds or longer count as TrueView views and fill remarketing lists. [M] Google suggests at least 3 video types: one horizontal 15-second, one horizontal 60-second-to-3-minute and one vertical 10-to-60-second video. [M] With a Merchant Center feed, track engagements with a product feed; otherwise use sitelinks. [M]

Sources: F2111, F2110, F2116, F2112, F2113, F2114, F2115, F2117, F2125, F2118, F2119, F2120, F2165, F2166, F2167, F2168, F2169, F2133, F2218, F2217, F2219

#### Demand Gen with a product feed
**Demand Gen** campaigns run on visual surfaces such as YouTube, Discover, Gmail and Google Display Network. [M] A product feed lets it show product content inside image or video ads as a virtual storefront. [M] Ads are pulled dynamically from the linked Merchant Center feed and displayed as a carousel. [M]

Requirements and limits:
- A new feed can take up to 3 days to be approved, so plan for the delay. [M]
- At least 4 products per campaign for eligibility across all placements; 50 is best practice. [M]
- Only one feed label per campaign. [M]
- The feed must contain items available in each targeted country. [M]
- Bidding: Target CPA, Maximize Conversions, Maximize Clicks and Target CPC. [M]
- A video and products ad can include up to 5 videos. [M]
- Pausing the feed can hurt performance. [M]
- If other options do not suit, Demand Gen can run without a feed and without dynamic product data. [M]
- Hotel ads cannot be paused inside an active campaign; pause the campaign and build a new one with hotel feeds off. [M]

Creative guidance: each ad group should have at least 3 images or videos in each aspect ratio (vertical, square, landscape). [M] Video assets must be 10 seconds or more, with up to 15 per orientation. [M] Google says running both video and image ads gives on average 6% more conversions per dollar than image-only. [M] Google suggests social-like CPA or ROAS targets, lookalike audiences, and making sure campaigns are not limited by budget. [M]

Google's reported effect of feeds: on average 33% more conversions at a similar CPA; established campaigns with large selections typically see a 33% conversion increase; and shallow-conversion campaigns see on average 18% more clicks at similar cost. [M] Worked example [I]: 150 conversions a month at a $20 CPA (spend $3,000) would become about 200 conversions (150 x 1.33 = 199.5) at about the same CPA if the average held.

Checkout links, as of April 2025: available on Demand Gen campaigns serving YouTube In-stream, on Performance Max and in organic shopping results; checkout can be enabled per product with a checkout link template attribute in the feed; advertisers providing checkout URLs saw an average 11% increase in conversion value at similar CPA in Demand Gen. [M]

Sources: F2155, F2135, F2136, F2137, F2134, F2138, F2139, F2142, F2140, F2141, F2143, F2152, F2213, F2158, F2220, F2159, F2174, F2175, F2173, F2160, F2144, F2145, F2197, F2198, F2199

#### App campaigns with a product feed
App campaigns build ads, optimize bids and match ads to high-value customers after you upload creative assets. [M] Product feeds can be added on YouTube Shorts, YouTube In-feed and mobile Display banners. [M] Google reports an average 11% conversion uplift and a 14% install uplift. [M] Another Google page states an average uplift of about 10% in installs. [M] That page also says Hotel Center feeds work only in App campaigns for installs, are meant to improve performance after the campaign stabilizes rather than shorten learning, and run on different inventory from Hotel Ads, so Google says they do not cannibalize Hotel Ads. [M]

**Promotion assets** for App campaigns are not generally available; open-beta access is through the Account Manager. [M] They serve on Google Display Network and YouTube. [M] Levels: ad group, campaign or account. The most specific level wins: ad group beats campaign beats account. [M] Account-level assets apply automatically to all eligible campaigns and also when you add existing assets to a new App campaign. [M]

Web to App Connect works on Android and iOS across Search, Shopping and Performance Max; access is arranged through the Account Manager, and Google reports on average a 2x higher conversion rate for app clicks than mobile website clicks. [M]

Sources: F2126, F2127, F2128, F2129, F2210, F1923, F1924, F1925, F2130, F2148, F2131, F2132, F2150, F2177, F2149, F2151, F1883, F1884, F1885

#### Shorts and channel reporting
Product feeds on Performance Max, App, Demand Gen, Video reach and Video view campaigns are eligible to run on Shorts. [M] Video ads longer than 60 seconds can serve on Shorts and play until 180 seconds before looping, but Google recommends under 60 seconds. [M] Vertical video serves on all Shorts surfaces; horizontal or square only on some, such as desktop and connected TV. [M] An engaged view is counted at 5 seconds watched or a call-to-action click. [M]

The channel performance report supports Performance Max and Demand Gen. [M] It has a Format dropdown: ads using product data, ads using video, or all ads. [M] Ads cannot show effectively on a channel without at least one video asset. [M] It includes all conversions, including offline. [M] Video ads with product data on YouTube are not currently classed as ads with product data there. [M] After significant changes allow 1 to 2 weeks to stabilize. [M]

Sources: F2191, F2179, F2180, F2181, F2186, F2187, F2184, F2200, F2201, F2202, F2203, F2211, F2204

#### Profit reporting from the feed
Profit reporting requires the `cost_of_goods_sold` (COGS) attribute in the product feed. [M] Gross profit needs cart data from purchase conversions plus COGS; cross-sell gross profit and lead COGS need both too. [M] Only purchase events are processed for cart data, and the conversion setup must capture all required cart parameters. [M] Reporting covers biddable purchase conversions using the Google tag or Tag Manager, plus imported SA360, Analytics or Firebase conversions. [M] Existing Google Ads or SA360 conversion tracking users can add cart data to their existing tag. [M] Cart-data reports are in the Performance summary section of the Template gallery. [M]

Worked example [I]: a customer buys 2 units at $40 each. Revenue is $80. With a feed COGS of $25 per unit, COGS is $50 and gross profit is $30.

Sources: F2164, F2206, F2207, F2208, F2209, F1910, F2044, F2018, F2099, F2059, F1922

#### Other feed types
Hotel and vacation-rental feeds are managed in Google Hotel Center, and things-to-do and event feeds in Actions Center. [M] Hotel campaigns can only use "Your data" audience segments. [M] Joining Events Ticketing requires contacting a Google Representative. [M] Later feed changes do not update images copied into the Asset Library. [M] Standard Shopping campaigns suit advertisers wanting full control over assets and do not yet support extra creative assets; during setup you can choose between Performance Max and continuing with Shopping. [M]

Sources: F1939, F1942, F1929, F2170, F2215, F2231, F1928

### 2.17 Vehicle ads

[**Vehicle ads**](14-glossary.md#vehicle-ads) are ads that show individual cars from a dealer's or manufacturer's inventory, built from a product feed in the same way Shopping ads are built from a retailer's feed. Instead of price and brand, the feed carries car-specific fields such as the vehicle identification number, mileage, trim and fuel consumption. This section is a short overview of who can use the format, which vehicles are allowed, the main attributes and their country-specific rules, and the beta formats around it. Everything here is as of December 2026 and several parts are still in beta.

#### Who can use vehicle ads, and where
Vehicle ads are being opened country by country. The open beta countries are the UK, France, Germany, Spain, Italy and the Netherlands [M]. Auto advertisers in countries that are still in closed beta are told to contact their Google sales representative to join [M]. An advertiser in an open beta country checks the prerequisites and then submits a contact form once the requirements are met [M]. Activation can proceed once the Merchant Center account has been allowlisted, which means Google has switched the feature on for that specific account [M].

Three account rules apply:
- The business country must match the country the ads target [M].
- An existing advanced account cannot host a Vehicle ads sub-account that targets a country outside the European Economic Area (EEA) and the UK [M].
- Only direct sellers may take part. Brokers are not allowed [M].

Many dealers do not build feeds themselves. A **vehicle feed service provider** is a company that builds and sends the feed for a dealership. To use one, contact an existing provider and ask it to activate your dealership for Vehicle ads [M]. The provider program automatically enrolls eligible dealer and auto-advertiser sub-accounts into Vehicle Ads [M].

Separately, vehicle feeds can also drive Search ads, but only for advertisers in the United States [M]. For these ads, vehicle offer impressions and clicks show up in the Vehicle asset row when you segment by Click type [M]. You are never charged for more than 2 clicks per ad impression on vehicle offers [M].

Sources: F2316-F2320, F2262, F2314, F2315, F2341-F2343, F2490

#### Which vehicles are allowed
Allowed vehicles are non-commercial and passenger vehicles, including recreational vehicles, ATVs (all-terrain vehicles), UTVs (utility task vehicles), RVs, non-motorized trailers and campers [M]. These are excluded [M]:
- motorcycles, boats, planes, farm vehicles, go-karts, race cars and vehicles that need a commercial licence;
- vehicles offered on subscription;
- vehicle auctions and auction pricing;
- parts, accessories, tires and services.

Two further features are in beta: online delivery of vehicles, and multi-state sellers in a single account [M]. The help pages warn that beta features may not show everywhere, can change at any time and may never fully launch [M]. Automatic image improvements are not supported for vehicle ad images at present [M].

Sources: F2257-F2261, F2263-F2265, F2255

#### Core identity attributes
Each vehicle is one offer in the feed. The identity attributes say which car it is.

| Attribute | Rule | Where it differs |
|---|---|---|
| [**VIN**](14-glossary.md#vin) (vehicle identification number) | Must be 17 digits and unique for each vehicle; not a repeated field [M] | Optional in France, Germany, Italy, Japan, Spain, the Netherlands and the UK, and optional for build-to-order offers [M] |
| `model` | Car model name only, up to 150 characters; no trim or edition words [M] | |
| `trim` | Only the trim, not the model name [M] | |
| `year` | Required for all vehicle ads [M] | Optional in France, Italy, Spain and Germany [M] |
| `mileage` | How far the car has been driven; units Km, KM or km for kilometers, Miles, MILES or miles for miles; zero is fine for a new car [M] | |
| `condition` | Must match the condition on the landing page [M] | A vehicle counts as new only if its maximum mileage is 200 miles or 200 kilometers [M] |
| `body_style` | Give an accurate value; it can improve performance [M] | |
| `vehicle_option` | Repeated field, up to 200 values of up to 256 characters each [M] | In the Merchant API it is a comma-separated list [M] |
| `certified_pre-owned` | Optional yes or no; use yes only for OEM (original equipment manufacturer) certified pre-owned cars [M] | |
| `msrp` | Number plus ISO 4217 currency code, for example 20000.00 USD [M] | |
| `mandatory inspection included` | yes or no; yes means mandatory inspection and maintenance are done before delivery [M] | |

A worked example: a dealer sells a car whose full name is "Corolla XSE". The `model` is submitted as "Corolla" and the `trim` as "XSE". Putting "Corolla XSE" in `model` breaks the rule that `model` holds the model name only [M][I]. If the car has 150 km on the odometer it can be listed as new, because 150 is below the 200 km limit; at 250 km it must be listed as used [M][I]. If the feed says new but the landing page says used, that is a condition mismatch and the offer is at risk [M]. After fixing a mileage or condition issue you request a re-review [M].

Accurate values for engine, body style, installed options and emission standard are each described as able to improve vehicle ad performance [M]. The help pages do not say by how much.

Sources: F2336, F2447, F2283, F2284, F2285, F2286, F2337, F2282, F2338, F2269, F2290, F2449, F2450, F2334, F2335, F2511, F2333, F2297, F2298, F2293, F2294, F2369, F2291, F2292, F2281, F2323-F2325, F2289, F2295, F2308

#### Engine, emissions and efficiency attributes
These attributes mostly serve European legal display rules. They are required in some countries and optional in others.

| Attribute | What it holds | Requirement |
|---|---|---|
| `engine` | gasoline, diesel, electric, hybrid, lpg, methane, natural_gas, plug-in_hybrid or other [M] | Required in Germany, Italy and Spain; optional elsewhere [M] |
| `fuel_consumption` | Liters used per 100 km, written like a number plus l/100km with a lowercase l; kg/100km for natural gas engines [M] | Required for new vehicles in Germany, Italy, Spain and the Netherlands with gasoline, diesel, hybrid or plug-in hybrid engines; optional elsewhere [M] |
| CO2 emissions | Grams per km, measured in the combined test cycle; enter 0 g/km for electric [M] | Required for new vehicles in Germany, Italy, Spain and the Netherlands [M] |
| `energy_consumption` | kWh used per 100 km, for example 17.2 kWh/100km, combined test cycle [M] | Required for new electric or plug-in hybrid vehicles in Germany, Italy, Spain and the Netherlands; optional elsewhere [M] |
| `electric_range` | Distance on electric power, combined test cycle, in km or miles units [M] | Required for new electric or plug-in hybrid ads in Germany; leave blank for other vehicles [M] |
| `date_first_registered` | Date of first registration [M] | On used vehicle ads, Japan shows only the year; France, Italy, Spain and Germany show year and month [M] |
| `warranty` | Optional, Japan only [M] | See below |

For plug-in hybrids the fuel consumption, CO2 and energy values must be the combined weighted values; for all other engine types they are the plain combined values [M]. The "combined test cycle" is the standardized laboratory driving test that mixes city and highway driving [I].

The warranty attribute lists its sub-attributes in the same order as the attribute name, separated by colons [M]. The duration is an optional whole number of months and its unit can be month or year, defaulting to month [M]. The mileage sub-attribute is an optional whole number of kilometers [M]. If no warranty is given the vehicle is treated as having no warranty [M]. The help page example for a 36-month warranty is `warranty(duration:mileage)` with the value `36:30000 km` [M].

Sources: F2287, F2288, F2448, F2299, F2300, F2452-F2454, F2303, F2455-F2458, F2304, F2305, F2459-F2462, F2311, F2483-F2485, F2301, F2302, F2327-F2330, F2393-F2395, F2495-F2497

#### Store codes and fulfillment
A **store code** is the identifier of one dealership location as it is set up in Merchant Center. Vehicle ads match each vehicle to a dealership location through it [M]. Store codes are submitted in `vehicle_fulfillment` or `store_code` [M].

`vehicle_fulfillment` describes how a customer can obtain the car. It can be repeated up to 3 times per offer, once per option type [M]. When the option is `in_store`, the store code sub-attribute must carry one or more store codes [M]. The help pages give the store-code limit as 64, and also say in-store fulfillment supports up to 500 store codes separated by colons [M]. A colon that is part of a value rather than a separator must be wrapped in double quotes [M].

For feeds, you do not need both `vehicle_fulfillment` and a top-level `store_code`: the top-level `store_code` equals `vehicle_fulfillment` with the in-store option [M]. The Merchant API page differs: there the store code must go inside `vehicle_fulfillment` and is not a standalone attribute [M]. The two pages cover different submission routes, so follow the page for the route you use [I]. For store pickup the help pages also say customers must see fulfillment options before entering payment information, and define pickup SLA (service level agreement) as the maximum time to fulfill an online order to one of your stores [M].

Sources: F2256, F2321, F2273, F2277, F2278, F2276, F2446, F2279, F2280, F2367, F2368, F2306, F2307

#### Installment offers (finance and lease)
The `installment` attribute lets an ad show a monthly payment instead of only the full price. It is available for vehicle ads in nine listed countries [M]. The attribute and all its sub-attributes must be written in English only [M]. In a text feed you write the attribute header and then the sub-attributes in parentheses, separated by colons [M].

| Sub-attribute | Rule |
|---|---|
| `months` | Number of payments [M] |
| `amount` | Monthly payment [M] |
| `downpayment` | Defaults to 0.00 if missing, but provide it explicitly even if zero so the ad shows an accurate picture [M] |
| `credit_type` | finance or lease; defaults to finance [M] |
| `total_amount` | Required for finance offers in Spain and Italy; in Italy it must be a stated value, not a formula [M] |
| `finance`, `lease`, `mileage_allowance` | Other listed sub-attributes [M] |

Worked example from the help page for Spain: 72 months at 300.00 EUR per month with a 2000.00 EUR downpayment, finance, APR (annual percentage rate) 4.5, total amount 21600.00 EUR [M]. The total follows: 72 x 300.00 = 21,600.00 EUR, which matches the page; the downpayment is separate [I].

Rules that prevent disapprovals:
- Do not put the monthly amount in `price`. `price` must be the full up-front price and installment is a separate alternative [M].
- Amount, months and downpayment in the feed must match the default values shown when the landing page loads. Keep the feed synced to the website to avoid "Installment mismatch" disapprovals [M].
- The landing page must give complete offer details that comply with local law, and the option must not require a loyalty card [M].
- Figures on the ad are estimates based on a representative example on the landing page [M].
- Finance offers count as credit offers and are subject to restricted targeting in personalised advertising [M].

Sources: F2349-F2362, F2396-F2400, F2515-F2519

#### Build-to-order vehicles
A **build-to-order (BTO)** vehicle is one that is not in stock but can be configured and ordered by the customer. BTO vehicle ads are a beta feature that requires online fulfillment [M]. They serve to a small share of traffic in the US, Germany, France, the Netherlands, Italy, Spain, the UK, Australia and Canada; advertisers elsewhere can upload them but they serve only after the format launches in their country [M]. Using online fulfillment requires your account to be allowlisted by Google [M]; the criteria are that you promote build-to-order offers and can provide national delivery [M].

Required setup:
1. Set `availability` to `build_to_order` [M].
2. Set `vehicle_fulfillment` to `online`. If availability is BTO and fulfillment is not online, the offer is disapproved and does not appear [M].
3. Set `condition` to NEW. A used or pre-owned vehicle cannot be build-to-order [M].
4. Make the landing page represent one specific vehicle model [M].
5. For US ads, the configurator flow must connect the user with a franchised dealer to fulfill the order [M].
6. End the customization journey with a clear call to action such as "Get a quote" or "Call to order" [M].

The `installment` attribute is not supported for BTO ads and is not displayed even if submitted [M]. VIN is optional for BTO offers, and the all-in price attribute is optional for used BTO cars [M]. The last point sits oddly beside the rule that used cars cannot be BTO, and the help pages do not reconcile it.

Sources: F2270-F2275, F2339, F2340, F2344-F2347, F2370-F2378, F2284, F2296

#### Manufacturer model feeds on Search ads
A separate beta format, automotive model feeds on search ads, shows tiles for vehicle models (not individual cars) under a text ad. Only vehicle manufacturers (OEM brands) are eligible, you must contact a Google sales representative to take part, and you need an active Search campaign [M]. It is available only in the US, Canada, Australia and the UK [M]. On mobile it typically shows 2 to 5 vehicle tiles below the text ad [M].

Feed rules: `Model` is required and must not include the make or the body style unless that is part of the official name; `Year` is optional and 4 digits; Optional Features are separated by semicolons, not commas; the Build & Price page URL is an optional link to the configurator page; engine type is optional and, if used, one of gasoline, diesel, electric, hybrid, plug in hybrid or other [M]. Advertisers are not charged for more than 2 clicks per ad impression [M]. Performance is viewed by segmenting by Click type and checking the Vehicle asset row [M].

Sources: F2379-F2388, F2535, F2536

#### Setting up the data source through the Merchant API
To create a vehicle ads data source in the Merchant API, use the `accounts.dataSources.create` method [M]. The `destinations` field is required and is set by enabling the destination in the data source object [M]. `legacyLocal` must be declared true, because Vehicle Ads is an explicitly local destination [M]. The `dataSourceId` must be included whenever you add or edit vehicle offers, and an existing one is found with `accounts.dataSources.list` [M]. Feed headers must stay in the original English attribute names even in a non-English feed [M].

Common mistakes the help pages point to: putting trim words in `model`; using a monthly amount as `price`; setting BTO without online fulfillment; and letting feed values drift from the landing page [M][I].

Sources: F2363-F2366, F2520, F2390

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Identifiers and visibility
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer (Google advisor), as of December 2026 [A] | Manufactured products without valid GTINs, MPNs or brand attributes get suppressed. | Take a few products with missing identifiers, note their status in the product diagnostics, add valid identifiers, and compare impressions over the following weeks. | The platform's pages say an incorrect GTIN causes disapproval and a product that has a GTIN but is sent without one may have limited visibility; they do not use the word "suppressed" for missing MPN or brand. |

Sources: F505, F455, F456

#### Titles and images
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor, December 2026 [A] | Promotional text overlays, watermarks or low resolution in product images cause immediate disapprovals | Upload one test product with a watermark and one without; check status in diagnostics | The help pages forbid promotional text, watermarks and borders; "immediate" and low resolution are not stated |

#### Price, availability and shipping
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor, December 2026 [A] | Automatic item updates let Google update price and availability from schema.org structured data | Turn it on for a few products, change the page price, check whether Merchant Center follows | Matches the rule that structured data must match the page; the setting itself is not described by a help page found |
| Same [A] | Fetch the feed daily or connect through the Merchant API to avoid mismatches | Compare mismatch counts before and after daily fetching | No platform page found says this |
| Same [A] | A shipping cost discrepancy occurs when checkout shipping is higher than the cost in Merchant Center | Run test orders to two regions and compare to configured rates | No platform page found says this exact cause |
| Same [A] | Slightly overestimate flat rates rather than underestimate | Raise flat rates a little and watch shipping issues and conversion rate | No platform page found says this |

Sources: F875, F876, F877, F878, F879

#### Feeds and submission, diagnostics, and overlap with Performance Max
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer, December 2026 [A] | Product feeds expire after 30 days of inactivity and campaigns then stop serving | In a test account, stop updating a small data source and watch its status in Merchant Center for 31 days | Partly supported: one help page says store data sources should be re-uploaded at least every 30 days to avoid expiry, but it concerns store data and no page found extends the rule to every product feed |
| AI assistant answer, December 2026 [A] | Products are disapproved immediately when the price or stock status in the feed differs from what Google's crawler sees on the website | Change a price on a test page without updating the feed, then record when the product status changes | No page found says "immediately" or names this exact trigger |
| AI assistant answer, December 2026 [A] | If a Performance Max campaign runs out of daily budget or its delivery is restricted, Standard Shopping can serve ads for the overlapping products | Run both campaigns on the same products, cap the Performance Max budget low, and compare impressions per campaign | No page found describes this fallback |
| AI assistant answer, December 2026 [A] | Specific product groups can be excluded from Performance Max and kept only in Standard Shopping to prevent overlap | Exclude one group in Performance Max, confirm in the product report that the group serves only in Shopping | Partly supported: help pages say overlap can be avoided by excluding products |
| AI assistant answer, December 2026 [A] | The listing groups page shows which products are currently active or filtered, and can be used to check partitioning and status | Compare the listing groups page with the Products tab for the same campaign | No page found describes this page in these terms; the help pages point to the Products tab for status |

Sources: F1213, F1147, F1212, F1286, F1396, F1382, F1397, F1398

#### Performance Max and standard Shopping together (AI assistant answers, [A])
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor (date not recorded) | When standard Shopping and Performance Max advertise the same products in one account, Performance Max automatically takes priority [A] | Run both on the same product set and compare impression share per campaign in the item-level report | The help pages found do not state priority rules; they only say changes must be made in both |
| Google's AI advisor (date not recorded) | The High, Medium and Low priority settings only apply among standard Shopping campaigns and cannot override Performance Max [A] | Set Shopping priority High and watch whether Performance Max impressions on the same products drop | Not covered by a help page found |
| Google's AI advisor (date not recorded) | Compare the two with a 50/50 experiment for 4 to 6 weeks, excluding the 1 to 2 week ramp-up [A] | Create an experiment with a 50/50 split; exclude the first 1-2 weeks from analysis | Help pages recommend 4 to 6 weeks (longer if conversions are slow) and 1 to 2 conversion cycles; the 50/50 split and the exclusion of ramp-up are the assistant's own suggestion |

Sources: F1580, F1581, F1582

## 5. What is not known

- Merchant Center roles other than admin and standard (names, exact rights) were not found on any platform page.
- The step-by-step account creation screens, and how business information verification works, were not covered.
- The bundle attribute is required for bundles sold in Australia, Brazil, Czechia, France, Germany, Italy, Japan, Netherlands, Spain, Switzerland, the UK and the US [M] ([source](https://support.google.com/google-ads/answer/7052112?hl=en)); the countries where item_group_id is required are not listed in the facts reviewed here.
- The checksum calculation for GTINs is not explained; only that a correct check digit is required.
- Whether a suspended account's appeal has a stated review time was not found.
- What "Business Manager" is exactly, and how it relates to Merchant Center, is not defined on any platform page found.
- No platform page found states how often a feed must be fetched, only that data must be updated when price or stock change.
- No page found says which category rules (apparel, size) apply outside the six named countries beyond "all products available in different colours or sizes".
- A help page states the recommended minimum image size for business data feeds is 300 by 300 pixels [M] ([source](https://support.google.com/google-ads/answer/9958973?hl=en)); where help pages mention 500 x 500, it belongs to a different feed type, and no page found says which applies to Display business data feeds today.
- No page found gives the maximum number of variants per item group ID.
- No page found says how often Merchant Center fetches a scheduled product feed, or what file formats and size limits apply to Merchant Center product feeds. The file-type and limit statements in 2.6 come from the Google Ads business-feed help pages.
- No page found explains how a supplemental feed is matched to the main feed or whether it adds to or replaces values. Only the cost-of-goods use is described.
- The Google Ads feed page says accounts have limits on feeds and feed items but gives no numbers.
- It is not stated whether "products sold in different markets need a separate feed for each language and currency" is meant for Merchant Center product data or only for Google Ads business feeds.
- The 30-day re-upload rule is stated for store data; no page found says whether it applies to online product data sources.
- No page found lists all product statuses or states how long a disapproved product takes to be re-reviewed after a feed update (the 24–48 hour and 24–72 hour figures above come from specific store-data, label and ad-review pages).
- No page found says what "Eligible (limited)" thresholds are beyond the causes listed (missing attributes, low bids).
- One Google Ads feed page says ads with capital letters are disapproved; no page found says which fields this covers or how it applies to brand names that contain capitals.
- A help page states a Performance Max asset group needs 1 to 5 long headlines (90 characters each, 2 or more recommended) and 2 to 5 descriptions (90 characters each, 4 or more recommended) [M] ([source](https://support.google.com/google-ads/answer/10724748?hl=en)); the help pages found do not give the counts for the other asset types in these facts.
- No page found lists the setup requirements for running Performance Max with a Merchant Center feed, only that requirements exist.
- No page found states how standard Shopping and Performance Max are prioritised when both advertise the same product; only an AI-assistant answer says so (see hypotheses).
- A help page states local inventory ads will soon run by default in Shopping campaigns and tells advertisers who want separate online and local budgets to review settings before August 2026 [M] ([source](https://support.google.com/google-ads/answer/6275309?hl=en)); another states that when a local inventory feed is set up in Merchant Center, they serve by default in Shopping, Performance Max and Demand Gen campaigns [M] ([source](https://support.google.com/google-ads/answer/7232982?hl=en)); neither fact carries a date, so the default as of December 2026 is not confirmed.
- No page found says how to submit store data for more than 10,000 stores.
- promotion_id is required for promotions in Australia, France, Germany, India, the UK and the US [M] ([source](https://support.google.com/google-ads/answer/7052112?hl=en)). Review rules for Merchant Center promotions (beyond a 24-48 hour wait) are not given, and neither are the full promotion attribute list.
- A help page states store ratings need enough unique reviews for the country within the last 24 months, collected through Google Customer Reviews or third-party review partners [M] ([source](https://support.google.com/google-ads/answer/2375474?hl=en)); no page found gives the exact minimum for seller ratings or exactly where ratings display.
- The help pages do not define how the Combinations or channel performance reports attribute conversions beyond what is stated; the channel performance report is in beta and limited by allowlisting.
- Item-level reporting for dynamic remarketing: a help page states Google Ads does not offer it, so item-level tracking needs your own tracking system [M] ([source](https://support.google.com/google-ads/answer/6287125?hl=en)).
- How long dynamic remarketing feed review takes: a help page states it can take up to 3 days when a newly enabled campaign with dynamic ads has a feed that has not yet been reviewed [M] ([source](https://support.google.com/google-ads/answer/3103509?hl=en)); pages also say high-traffic products go first.
- The full list of ValueTrack parameters and which each campaign type supports: the pages found name only a few, so check the Google Ads parameter list directly.
- A help page states that when a ValueTrack parameter sits next to other URL parameters in a tracking template, you add a listed character sequence after it, such as ? after {lpurl} at the beginning [M] ([source](https://support.google.com/google-ads/answer/6305348?hl=en)); the full separator sequence for every case is not shown in these facts.
- Two Google pages give different average install uplifts for app campaigns with product feeds (14% and about 10%); no page explains the difference.
- A help page states Merchant Center custom labels do not work for dynamic remarketing [M] ([source](https://support.google.com/google-ads/answer/7288243?hl=en)); whether another segmentation can replace them is not stated beyond feed label matching.
- Demand Gen Display Network and channel controls were described as "coming in March" with no year given on the page.
- A help page states the `installment` attribute is currently available for vehicle ads in Canada, France, Germany, Italy, Japan, Netherlands, Spain, United Kingdom and United States [M] ([source](https://support.google.com/google-ads/answer/17035779?hl=en)).
- The store-code limit is stated as 64 and also as up to 500 colon-delimited codes for in-store fulfillment; the pages do not say how these two numbers relate. A help page states the store code is not a standalone attribute and must be provided within `vehicle_fulfillment` [M] ([source](https://support.google.com/google-ads/answer/17066350?hl=en)); whether the feed and Merchant API differ is not stated.
- The warranty example describes a 36-month warranty "with unlimited mileage" yet gives a value of 36:30000 km; no page explains this.
- Two vehicle attributes apply to electric and plug-in hybrid vehicles: a help page states `energy_consumption` is required for new electric or plug-in hybrid vehicles in Germany, Italy, Spain and Netherlands [M] ([source](https://support.google.com/google-ads/answer/14546149?hl=en)); another states `electric_range` is required for new ones in Germany and optional for used ones in Germany [M] ([source](https://support.google.com/google-ads/answer/15162232?hl=en)).
- No page found says how much accurate engine, body style, option or emission-standard values improve performance, or what the BTO "small share" of traffic is.
- The criteria for the beta features (online delivery, multi-state sellers) are not fully listed, and the pages say they may never fully launch.
- The all-in price attribute is called optional for used BTO cars even though used cars cannot be BTO; this is unresolved.

## 6. Check yourself

1. Why does a shop need both a Merchant Center account and a link to Google Ads before a Shopping campaign can serve?
   **Answer:** The product facts live in Merchant Center while the campaigns are created and paid for in Google Ads. If the two accounts are not linked, products are not eligible to serve in Shopping campaigns, and a campaign has nothing to read.

2. After an admin removes the Merchant Center link, what happens to the account's campaigns?
   **Answer:** Campaigns that rely on Merchant Center product information stop serving ads, while the account's other campaign types keep serving.

3. A feed was last refreshed on 1 March and nobody touches it. What happens, and what extra delay should you expect after fixing it?
   **Answer:** Feeds must be refreshed every 30 days, and products expire 30 days after their last refresh, so around 31 March the campaign that depends on it stops serving. After a fix, changes can take 24 to 48 hours to sync to Google Ads, so ads may not return for a day or two.

4. A branded kettle has a manufacturer barcode but you have not looked it up. Should you set `identifier_exists` to no? What if it is a handmade candle with an invented brand and no barcode?
   **Answer:** No for the kettle: look up the GTIN, because setting no on a product that has identifiers may get it disapproved. For the candle, the brand-plus-MPN pair cannot be completed, so `identifier_exists` = no is correct.

5. Why do variants of one T-shirt need the same `item_group_id` but different `id` values?
   **Answer:** Each size and colour is its own product row with its own `id`, but the shared `item_group_id` tells Google they are versions of one product. Without it, responsive ads may show near-identical pictures, since they do not repeat items that share the same group ID.

6. The feed says 49.00 USD and the landing page says 54.00 USD. What is the risk and how is it cleared?
   **Answer:** Price in the data source and structured data must exactly match the landing page, so the product is at risk of disapproval. Update the feed price, then allow 24 to 48 hours after a re-crawl for the correction to show.

7. You paused a product on 1 March and want it off for a month. What should you do instead?
   **Answer:** A pause longer than 14 days leads to disapproval. Use the `excluded_destination` attribute, which keeps the item out of Shopping ads or free listings while it stays in Merchant Center.

8. You subdivide an "All products" group (max CPC 0.50 USD) by brand and save without editing bids. What bids do the new groups have, and can the parent still carry its own bid?
   **Answer:** New groups inherit the 0.50 USD bid of the group that was subdivided. A subdivided product group cannot have its own bid; bids are set on the undivided groups.

9. A Performance Max campaign converts at 2% of clicks. Roughly how many clicks a day does it need to reach the stability threshold?
   **Answer:** The help pages say at least 15 conversions over 30 days are needed. At 2%, that is about 750 clicks in 30 days, or about 25 clicks a day.

10. A dynamic remarketing tag sent 1,000 events in a week and only 250 carried an item ID found in the feed. What does that tell you?
    **Answer:** The key match rate is 25%, below the 30% line that signals a setup problem, so item IDs from the tag probably do not match the feed IDs exactly.

## 7. Connects to

- [01 — System model](01-system-model.md): the auction, bidding and learning-period ideas that sit behind Shopping and Performance Max delivery.
- [02 — Signals](02-signals.md): conversion tags and cart data whose item IDs must match Merchant Center product IDs.
- [03 — Campaign structure](03-campaign-structure.md): where Shopping, Performance Max, Demand Gen, video and app campaigns sit and how the feed feeds them.
- [05 — Audiences](05-audiences.md): negative keywords, audience signals and remarketing lists that steer retail campaigns.
- [06 — Creative](06-creative.md): asset group images, text and video that Performance Max combines with the feed.
- [10 — Measurement](10-measurement.md): attribution and incrementality for store sales, store visits and product-level results.
- [11 — Diagnostics](11-diagnostics.md): the fixed-order approach to performance drops, with product issues as one of the first places to look.
- [13 — Policy and privacy](13-policy-privacy.md): Shopping policies, restricted content and the rules on personal data in tags and feeds.
