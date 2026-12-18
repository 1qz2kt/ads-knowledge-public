# 07 — Catalog and commerce

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-18 (ROI protection and gross revenue corrected, return figures and LIVE ROI added, T-09; see section 8); earlier: 2026-12-17 (catch-all blocks folded into their topics, no statement changed; see section 8); earlier: 2026-12-05 (3 statements that said something was not known corrected from platform pages)

**Where this sits:** This module is where the campaign you built in the earlier modules gets something to sell. It sits after the modules on signals, campaign structure, bidding, audiences and creative, because catalog and shop ads reuse all of them, and it feeds the diagnostics module when numbers look wrong.
**Read first:** [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Build a catalog, choose how products get into it, and keep it in step with your website.
- Read the match rate, find why shopper events fail to match items, and fix the cause.
- Launch catalog ads and tell which shop ad formats can still be created and which are now GMV Max.
- Connect a TikTok Shop, Seller Center, Business Center and ad account so that a GMV Max campaign can run.
- Set a Product or LIVE GMV Max campaign, judge it fairly, and predict which older ads it pauses.

## 1. The idea in plain words

Picture a market stall with a long shelf of goods. A passer-by stops at one item, and you wish you could shout "that one, here is the price, buy it now" at exactly that person. TikTok can do this, but only if it knows your shelf. The shelf is your catalog: one list of everything you sell, each item with a name, a picture, a price and a link.

Then the shop has to tell TikTok what shoppers do. Each time someone views, adds to a basket or pays, your website or app sends a short note naming the item. TikTok looks the name up in your list. If it finds it, it can show that person that item, or a close one, without you making a separate ad for each product. If the name on the note does not match the name on the list, the lookup fails and the note is wasted. Most catalog trouble is really a naming or upkeep problem: IDs that differ by a letter, prices that are out of date, products split over several lists.

The second half of the story is selling inside TikTok itself. Here you have a TikTok Shop, a seller back-end, and an ad account, and these must all be linked and authorized before anything runs. Over time, TikTok has moved shop advertising to one automated campaign type. You choose products, a return you want and a budget, and the system decides where and how to show them, and it also gets credit for sales that came from organic posts and creators. That makes it powerful and easy to misread, because its numbers are not the same as the older ad types it replaces, and starting it can pause the older ads without asking.

A beginner should care because this is where ad spend turns directly into orders, and where small mistakes in lists, links and permissions quietly stop everything.

### Key terms used in this module

- [**catalog**](14-glossary.md#catalog): your shelf of items. The stored list of things you want to advertise, held in Catalog Manager; each entry is an item, such as a product, flight, hotel, vehicle or streaming title. [M]
- [**product feed**](14-glossary.md#product-feed): the list as a file or link. One row per item, one column per field (title, price, image and so on); TikTok can re-read a feed link on a schedule. [M]
- [**SKU**](14-glossary.md#sku): your own code for one exact thing you sell. A stock keeping unit, for example one shirt in one colour and size; in the catalog it is sku_id, it must be unique and it cannot be edited later. [M]
- [**product ID**](14-glossary.md#product-id): the name on the shopper note. The identifier your website or app sends in its events as content_id; it must equal the catalog's identifier for the event to match. [M]
- [**product set**](14-glossary.md#product-set): a smaller list taken from the catalog. A named subset chosen with filter rules. [M]
- [**catalog ad**](14-glossary.md#catalog-ad): an ad whose products come from the catalog, not one fixed page. Created under the Sales objective, it needs at least 4 deliverable products that are in stock, approved and activated. [M]
- [**match rate**](14-glossary.md#match-rate): how many shopper notes find their item. Events matched with content IDs divided by all events with content IDs; the help pages say to keep it above 90% for Video Shopping Ads. [M]
- [**pixel**](14-glossary.md#pixel): tracking code on a website; a connected app can send the same kind of data. Both send events, records of a shopper action such as View Content, Add to Cart or Complete Payment. [M]
- [**Business Center**](14-glossary.md#business-center): the account area where catalogs, pixels, apps, shops and ad accounts are owned and shared with partners. The catalog and its pixel or app must belong to the same one. [M]
- [**Spark Ads**](14-glossary.md#spark-ads): an ad made from an existing organic TikTok post, so the post keeps its likes and comments. [M]
- [**Video Shopping Ads**](14-glossary.md#video-shopping-ads): a video ad with shopping options added so the viewer can tap through to the products. With TikTok Shop as the destination they can no longer be created; they can still be created with Showcase. [M]
- [**TikTok Shop**](14-glossary.md#tiktok-shop): the in-app store where the purchase is completed on TikTok. [M]
- [**Showcase**](14-glossary.md#showcase): the list of shop products attached to a TikTok account, reached by connecting the account to the ad account. [M]
- [**Seller Center**](14-glossary.md#seller-center): the seller's back-end for a TikTok Shop, with products, orders, affiliate settings, finance and an Ads tab. Ads Manager is where campaigns are built and reported. [M]
- [**GMV**](14-glossary.md#gmv): gross merchandise value. The total value of goods sold or ordered. [M]
- [**ROI**](14-glossary.md#roi): how much sales for each unit of ad cost. In GMV Max, GMV divided by ad cost; an ROI of 5 means US$5 of sales per US$1 spent. [M]
- [**GMV Max**](14-glossary.md#gmv-max): the automated shop campaign type. You set products, an ROI target and a daily budget, and the system decides where and how to show them. While it runs, every order for the chosen products is credited to it, including organic and affiliate orders. [M]
- [**primary ad account**](14-glossary.md#primary-ad-account): the one ad account a shop has authorized for GMV Max. Changing it pauses the GMV Max campaigns on the old account. [M]
- [**LIVE**](14-glossary.md#live): TikTok's livestream feature. LIVE Shopping Ads promote a stream with shopping options; LIVE GMV Max is the automated version covering the whole liveroom, paid and organic. [M]
- [**attribution window**](14-glossary.md#attribution-window): how long after an ad contact a purchase can still be credited to the ad. LIVE Shopping Ads offer 7-day click, 1-day view and 30-minute click. [M]
- [**commission**](14-glossary.md#commission): the percentage of a sale paid to a creator (affiliate) who promoted the product. Sellers can use affiliate videos as ads, which adds a second commission layer. [M]
- [**exclusive authorization**](14-glossary.md#exclusive-authorization): the permission by which a non-official TikTok account lets exactly one TikTok Ads account run LIVE GMV Max on it. [M]
- [**Enhanced Catalog Review**](14-glossary.md#enhanced-catalog-review): a check that is on by default for a new catalog and turns off automatically when available products fall below a set threshold. [M]

## 2. Mechanics

### 2.1 What a catalog is and why catalog ads exist

#### Catalog, item, product feed, SKU and product ID
A [**catalog**](14-glossary.md#catalog) is the stored list of things an advertiser wants to advertise, held in TikTok's tool called **Catalog Manager**. Each entry is an "item": a physical product for a shop, but also a flight, hotel, destination, vehicle or streaming title in the special catalog types covered in 2.5. Items reach the catalog in three ways: you type them in one by one (Manual), you give TikTok a web link that TikTok re-reads on a schedule (Data Feed Schedule), or you upload a file [M]. A [**product feed**](14-glossary.md#product-feed) is that list of items as a file or a link: one row per item, one column per field (title, price, image and so on). Which file types are allowed is in 2.3.

Every item needs an identifier that stays the same over time. For ordinary products this is the [**SKU**](14-glossary.md#sku) (stock keeping unit: the seller's own code for one exact sellable variant, for example one shirt in one colour and size). In the catalog the field is called sku_id; it must be unique for each item, and a duplicate ID is ignored rather than added twice [M]. Each new catalog product needs a unique SKU ID even when the products come from different data sources, and the SKU ID is the one product field that cannot be edited afterwards [M]. Variants of one product (the same shirt in several sizes) are tied together by sharing one item_group_id [M].

The [**product ID**](14-glossary.md#product-id) is the identifier that your website or app sends back to TikTok in its tracking events, in a parameter called content_id (or content_ids when several are sent). The whole system depends on it matching the catalog's identifier: for ordinary products the events carry product IDs such as SKUs [M], for hotels the hotel_id must equal the SKU ID used as content_id in the event source [M], and for vehicles content_id must equal the Vehicle ID field in the catalog [M]. A [**product set**](14-glossary.md#product-set) is a named subset of a catalog selected with filter rules; when you create one with filters you name it and choose how many of the filter rules a product must satisfy to be included [M].

Two more terms appear throughout. The **pixel** is TikTok's tracking code placed on a website, and a connected app can send the same kind of data; both send **events**, which are records of a shopper action such as View Content, Add to Cart or Complete Payment. The **Business Center** is the TikTok account area in which assets such as catalogs, pixels and apps are owned and shared with other members and partners.

Plain consequence [I]: the catalog is the "dictionary" of what you sell and the events are the "reports" of what shoppers did. A report is only useful if its product ID can be looked up in the dictionary.

#### Why catalog ads exist
A [**catalog ad**](14-glossary.md#catalog-ad) is an ad, created under the Sales advertising objective, whose products come from a catalog instead of from one fixed destination page [M]. The Sales objective with a catalog can create ads automatically that feature personalized product recommendations drawn from the catalog [M]. The mechanism behind this is [I]: because each shopper event names an item and the catalog describes that item (title, image, price, link), TikTok can build an ad around exactly the item a shopper looked at or a related one, without the advertiser making a separate ad per product. The help pages also advise using the full catalog for retargeting (showing ads to people who already interacted with your products) to engage the audience better [M].

| | Catalog ad | Non-catalog ad |
|---|---|---|
| Where the products come from | Items in the catalog | One ad, one destination URL entered at the ad level [M] |
| How many products | All products dynamically, or specific products (up to 20) [M] | Not covered here |
| Formats | Single video or image, carousel (two or more scrollable images), Catalog video, Dynamic format [M] | Not covered here |
| Needs a TikTok Shop | No, when the product source is a catalog [M] | Not covered here |
| Requires | At least 4 deliverable products that are in stock, approved and activated [M] | A valid destination URL at the ad level [M] |

#### Setting up a catalog ad (website or app sales)
1. Create a campaign with Sales as the advertising objective [M]. For an app catalog ad choose App as the sales destination; the App destination requires a product catalog [M].
2. In a Manual campaign turn on Use catalog to create ads for catalog products [M].
3. Choose which products appear. All products dynamically features every product in the catalog; Specific products lets you choose up to 20 [M]. If a video is linked to more than 20 products, Catalog Manager tries to match the most relevant products to each video [M].
4. Choose the ad format in the Ad Format section. Single Video or Image makes each creative a standalone ad delivered separately; carousel shows two or more scrollable images; Catalog video uses videos stored in the catalog (see 2.3) [M]. Autoselect from catalog and Add videos to catalog are available only with Dynamic format or Single video or image [M]. Turning on Add videos to catalog syncs new videos to Catalog Manager and links them to products [M].
5. To use [**Spark Ads**](14-glossary.md#spark-ads) (ads that run from a TikTok account's own posts), choose Use TikTok account under Identity [M].
6. Submit. Catalog Ads and the products in the catalog are reviewed before they appear; approved ads appear in the placements you chose, and you can edit the ads at any time from the Campaign tab in Ads Manager [M].

The requirement of four products matters: a catalog with three approved products, or with many products of which only three are in stock, cannot run [I].

#### Interactive add-ons and Catalog Videos in catalog ads
Interactive add-ons are extra elements shown with a Single Video or Catalog Video ad; they work with those two formats only [M]. Dynamic add-ons are selected automatically for Catalog video or Single video formats, while choosing one single add-on needs a manual Catalog Ads campaign [M]. The product card add-on occupies a 130px field along the bottom of the ad [M].

Catalog Videos are videos stored in Catalog Manager and linked to products. They are reused in all future Catalog Ad campaigns until you remove them, and they are rotated automatically and shown to people likely to engage with your products [M].

#### One catalog, not several
The help pages repeat the same advice in several places: put all items into one catalog [M]. The reason is the match rate (2.4): the help pages say to consolidate items to avoid split match rates, and that connecting several catalogs to one pixel or app can lower each catalog's rate [M]. Mechanism [I]: an event for an item that sits in catalog B counts as unmatched when it is checked against catalog A. Since 31 May 2024 the catalog match rate in Catalog Manager is calculated for the catalog's origin country [M]. The targeting location chosen when a catalog is created is the only location where ads featuring its products can be targeted [M].

#### Catalog Listing Ads
Catalog Listing Ads are available only in select markets and may change [M]. You opt products in or out with a toggle in Catalog Manager: at the bottom of the menu when creating a new catalog, in the Settings tab for an existing catalog [M]. After an opt-out request, products can take up to about 36 hours to be removed [M]. The pages used here do not describe how these ads look or where they appear.

#### Common mistakes
- Splitting products over several catalogs, which splits the match rate [M].
- Assuming a TikTok Shop is needed; it is not when the product source is a catalog [M].
- Letting the account-linking feature surprise you: the feature for linking and creating TikTok accounts in Ads Manager does not support Sales with Website, App or Website and App destination using an E-commerce catalog [M].

Sources: F1, F2, F3, F4, F5, F6, F8, F14, F15, F20, F26, F49, F53, F54, F58, F60, F65, F79–F96, F102–F104, F159–F165, F205, F211, F225, F226, F251, F289, F307, F327, F347, F355, F47, F188

### 2.2 Catalog fields and parameters

The help pages use the word "parameter" for two different things, and mixing them up causes many catalog problems. **Catalog product parameters** are the columns of the product feed, describing each item. **Event parameters** are extra pieces of data that the pixel or app sends with every shopper event, describing what happened. The two sets must agree on the product ID (2.1) or events cannot be matched (2.4).

#### Product fields: how many and how strict
Adding a product to a catalog needs 9 required product parameters and 27 optional ones [M]. A missing required field in a data feed file triggers an error message [M]. Catalog product parameters are available only for managed accounts in launched markets where Video Shopping Ads with a catalog (video ads that show products from a catalog) is present [M]. When you add products by hand with the Manually Add method, every product field is required except the video URL [M]; in manual upload the fields shown up front are the mandatory ones and optional fields appear when you expand the page [M]. All catalog data must be entered in Unicode (the universal text encoding); other text types are not supported and cause errors [M].

#### Important fields in a standard product feed
| Field | Rule or limit | Why it matters |
|---|---|---|
| sku_id | Unique for each item; duplicate IDs are ignored; valid Unicode only, no control or function characters [M] | It is the item's identity and cannot be edited later (2.1) |
| item_group_id | Variants of one product share the same value [M] | Groups sizes or colours of one product |
| price and currency | Currency follows the catalog's target country by default; the catalog's default currency must match the currency of the products in it; prices must match the landing page [M] | A price that differs from the landing page is a mismatch the shopper sees |
| sale_price | Required if you plan to use an overlay (a graphic laid over the ad) for discounted prices [M] | Without it the discount overlay has no value to show |
| sale_price_effective_date | Leave empty if the sale price has no end [M] | Avoids an end date being read from an empty value |
| availability | Keep updated to match the landing page; a mismatch can hurt ad performance [M] | |
| link (product URL) | Must stay active; 404 errors and empty pages can hurt ad performance [M] | |
| image_link | Must be given as an image link for URL or CSV uploads; supported image hosts are Imgur, Imgshare.io, Photobucket and Imageshack [M]; without image links, images must be uploaded with the manual upload method [M] | |
| additional_image_link | Up to 10 image URLs, each wrapped in double quotes [M] | |
| Images for square carousel ads | 1:1 images at least 500x500 [M] | |
| google_product_category | A preset value of the Google product taxonomy (Google's fixed category list), at most three levels [M] | |
| product_type | Shows only the first three category levels [M] | |
| custom_label fields | Each up to 100 characters [M] | Free text tags for grouping items |
| video_link (recommended) | Vertical 9:16, at least 720*1280, bitrate at least 516kbps, sound on with captions [M] | |
| ios_url, android_url | Required for retargeting delivery and Deeplinks; ios_url is required for iOS app re-engagement and must use schema format [M]. If one is filled and the user has the app installed, TikTok opens the app link first, otherwise the web URL [M] | A Deeplink opens a specific screen inside your app |
| productHisEval | Purchase count and good-feedback count separated by a colon [M] | For example 120:115 would mean 120 purchases and 115 good ratings [I] |

The pages used here give the totals (9 required, 27 optional) but do not name every field; check the live Catalog Manager template before building a feed.

Worked example for the price rule [I]: a shirt costs 25.00 USD on your website. If the catalog's default currency is EUR but the feed row says 25.00 with no currency, the item is read in the wrong currency; if the feed says 22.00 EUR while the landing page shows 25.00 USD, the price disagrees with the landing page. Either case breaks the rules above.

#### Event parameters
| Parameter | Rule |
|---|---|
| content_id | The product ID; it must be passed with events and match the catalog's format [M]. Do not use commas to separate several products in it [M] |
| quantity, price, currency, value | Must be sent with events for catalog matching [M] |
| price | The per-item price [M] |
| value | The total order price [M] |
| currency | An ISO currency code from the supported list; required for ROAS (return on ad spend, revenue divided by cost) [M] |
| content_name | A string giving the page or product name [M] |
| status | If used, the Events API (sending events from your server rather than the browser) may be required to share status changes [M] |

Worked example [M]: two $10 items in one order send price 10 and value 20. A second example [I]: an order with two units of a $10 item and one unit of a $25 item sends price 10 for the first, price 25 for the second, and value 45 (2 x 10 + 25).

Only events sent by Custom Code, the Events API or partner integrations support parameters; events set up with Event Builder do not send any back [M]. A shop that built all its events with Event Builder therefore sends no content ID, and its catalog match rate cannot rise [I].

#### URL parameters on the ad
To add tracking to the product link of a catalog ad, open Destination URL in the Ad details section and add a URL, enter the parameters you want and use +Add for custom ones [M]. UTM parameters (tags added to a link to label traffic by campaign, source and so on) built in Ads Manager override parameters added manually or by Catalog Manager rules, and do not change the catalog itself [M]. If you paste your own website URL, do not use the characters ?, & or = inside the UTM values [M].

#### Valid URLs also feed the Shopping Assistant
The TikTok Shopping Assistant answers viewers' questions by reading the product URL in Catalog Ads, or the ad-level destination URL in non-catalog ads, so valid URLs are needed in the catalog and the campaign [M]. For non-catalog ads, enter a valid destination URL at the ad level [M].

#### Disclosure for organic promotion
Organic content that promotes a brand, product or service should carry a commercial content label by turning on the content disclosure setting [M].

#### Common mistakes
- Prices or availability that differ from the landing page [M].
- Sending several product IDs in one content_id separated by commas [M].
- Building events with Event Builder and expecting product-level data [M].
- Putting ?, & or = inside pasted UTM values [M].

Sources: F12, F17, F18, F19, F20, F28, F29, F37, F38, F50, F56, F57, F58, F59, F152, F153, F178, F179, F180, F182, F208, F209, F210, F211, F212, F213, F214, F215, F216, F217, F218, F219, F221, F222, F234, F235, F236, F257, F270, F280, F281, F282, F283, F332, F344, F345, F351, F387, F388, F389, F390

#### General product fields and event parameters: exact rules
A **product feed** row is checked field by field. The help pages give these exact rules for the general catalog fields [M]:
| Field | Rule |
|---|---|
| title | No promotional text such as "free shipping" or "wholesale"; valid unicode only; no emoji |
| availability | Only: in stock, available for order, preorder, out of stock, discontinued |
| condition | Only: new, refurbished, used |
| image link | Should end in JPG or PNG |
| brand | A real brand name, not a meaningless value |
| age_group | Only: Newborn, Infant, Toddler, Kids, Adult (the page states an age range for each) |
| gender | Only: male, female, unisex |
| sale_price | Period as the decimal separator (for example 19.99, not 19,99) |
| sale_price_effective_date | Start and end date-time separated by a slash; start must be before end |
| shipping | Recommended format COUNTRY:STATE:SHIPPING_TYPE:PRICE:SERVICE; separate regions with semicolons |

Why this matters: a value outside an accepted list (for example "in-stock" or "Male") is not one of the listed values, so the row cannot be read as intended. This is [I] reasoning from the "accepts only" wording; the pages do not describe the exact error for each field.

#### GTIN
A **GTIN** (Global Trade Item Number) is the barcode number that identifies a product worldwide. The page sets the length by barcode type [M]:
| Barcode type | Required gtin length |
|---|---|
| North American UPC | 12 digits (GTIN-12); convert 8-digit UPC-E to 12 |
| European EAN | 13 digits (GTIN-13) |
| Book ISBN | 13 digits; convert ISBN-10 to ISBN-13 |
| Multipack ITF-14 | 14 digits |

If a product has both a shorter and a 13-digit code, include only the 13-digit number [M].
Sources: F1111–F1127

### 2.3 Creating and managing catalogs and feeds

#### Before you start: who may create a catalog
Catalog operators need Admin-level access to the Business Center; without it they cannot create new catalogs [M]. A streaming catalog needs the same Admin permission [M]. When you create a catalog you choose its target location, which becomes the only place ads featuring its products can be targeted, and its default currency, which must match the currency of the products in it [M]. For vertical catalogs you also choose an industry: Auto - Inventory or Auto - Model for automotive, and Flight, Hotel or Destination (beta) for travel [M] (details in 2.5). The help pages used here do not publish a single click-by-click path for the ordinary e-commerce catalog, so the steps below describe the stated options rather than every screen.

1. Confirm you have Admin access in the Business Center [M].
2. Create the catalog in Catalog Manager: name, target location, default currency (and industry for vertical catalogs) [M].
3. Add products by one of the three methods below.
4. Check the product source's Settings tab, which holds the display rules and the upload schedule [M].
5. Look at the diagnostics and match rate (2.4) before launching ads.

#### Three ways to add products
| Method | What it is | When to use it |
|---|---|---|
| Manual | You type each product in a form | A handful of items; every field is required except the video URL [M] |
| Data Feed Schedule | You give a link to a feed; TikTok re-reads it on a schedule | Recommended for inventory that changes, such as vehicles or flights [M] |
| File upload | You upload a file once | One-off loads; a CSV must follow TikTok's template or it is rejected [M] |

Travel catalogs have a fourth way, Import from Google (below) [M].

**Feed file rules.** A product data feed must be CSV, XML (RSS), XML (Atom), ZIP or GZ; a GZ file made with the tar command is not supported [M]. A catalog data file must be under 50GB and contain fewer than 20 million products [M]. A separate best-practice page tells businesses with a wide product range to split products into feeds of at most 50 million products each [M]. The two pages disagree on the number (20 million versus 50 million); until TikTok clarifies, keep each file below the lower number [I].

**Schedule rules.** On the streaming catalog page the upload frequency can be Hourly, Daily, Weekly or Monthly, and the feed URL can use http, https, ftp or sftp; a password-protected URL needs login details [M]. Whether other catalog types offer exactly the same frequencies is not stated on the pages used here.

Worked example [I]: a shop changes a price at 09:00 and its feed is read once a day at 02:00. For up to 17 hours (09:00 to 02:00 the next day) the catalog shows the old price while the landing page shows the new one, breaking the "price must match the landing page" rule from 2.2. An hourly schedule shrinks that window to about one hour. The help pages say to refresh the catalog daily so prices and availability match the website, and that the catalog needs a connected product source with products updated daily [M].

**Manual refresh.** In Catalog Manager open the Product Sources tab and use Request Data Now [M]. This syncs the latest product information from the feed source to the catalog [M]. Products synced by Data Feed Schedule should be manually refreshed after a period of inactivity and before running campaigns [M].

#### Editing and removing products, and catalog rules
Every product field can be edited except the SKU ID [M]. The Delete a Product option is carried out by ticking the product and choosing Disable from the menu [M]. Catalog rules change how feed data is displayed. Two options are described: "Apply now and to future upload" applies rules to the latest catalog and to all future updates, and "Save and apply" applies rules to every catalog update from that point on [M]. The two descriptions overlap; the pages used here do not say whether "Save and apply" also changes the current catalog.

#### Importing from Google Merchant Center
Travel catalog products can be imported from Google Merchant Center (GMC, Google's product-feed account) [M]. After connection, product data and catalog settings sync automatically from GMC [M]. The import works only for catalogs created or maintained with the Scheduled Fetch method in Google; it does not support GMC catalogs created by manual, file or API integration [M]. Connected GMC accounts can take up to 15 seconds to appear in the drop-down list, and a password-protected feed makes TikTok ask for the password [M].

To disconnect, go to Catalog Manager, open Product Sources and settings, and sign out under Import from Google Merchant Center [M]. Disconnecting does not delete the TikTok catalog; it only stops updates from the Google feed configuration, and afterwards the catalog runs independently of the Google feed [M].

#### Auto-generated catalogs
An auto-generated catalog is one TikTok builds from the advertiser's website, so a campaign can start without a hand-made feed. It must be available for the ad account before use, and you need permission to create or edit Sales campaigns [M]. It captures only six product fields from the website: main image, title, SKU ID, product ID, link and inventory [M]. Auto-generated catalogs may refresh product information from the website automatically, but if you manually edit an auto-generated product it may stop auto-updating [M]. For full control you may be prompted to upgrade it to a standard catalog [M]. A separate page on auto-generated catalogs for commerce adds two requirements: a TikTok pixel with content_id passback and a website with at least 2 products [M].

Because the catalog setting may be on by default in a new website-sales Sales campaign when an eligible auto-generated catalog exists, check the selected catalog in ad group setup and confirm it matches the website, product count and target country you want [M]. To stop using one, turn off the Catalog campaign setting in campaign setup, check the settings at campaign, ad group and ad levels (turning one setting off may not remove every catalog selection), and check the campaign summary to confirm no catalog is in use [M].

#### Auto-add images from product pages
For web-commerce catalogs, TikTok can add extra images found on your product pages. The feature is available only to selected web commerce clients and is on by default for eligible catalogs [M]. It uses only eligible images already publicly available on the landing pages; it creates, changes or adds no new images, and never replaces the main product image you supplied [M]. Added images may be used in all ad accounts linked to the catalog and in eligible Sales campaigns with carousel formats [M]. The crawler identifies itself with the User-Agent token TTAM_Multi_Images, which you can allow-list in robots, WAF (web application firewall), CDN or analytics settings [M]. The toggle is in Catalog Manager, Settings, Automatic catalog features; when you turn it off you choose whether to keep or remove previously added images, and removal deletes them from the catalog and stops their use in ads [M].

#### Catalog videos and templates
Videos can be added in Catalog Manager, or synced automatically to your video library when you set up a Catalog Ads campaign; Import from Ads Manager lets you choose existing library videos [M]. When selecting products for a video you can search by SKU ID, Title, Brand, SPU ID or Product ID (the page does not explain SPU ID), and you choose which products link to each video [M]. Uploaded videos stay in Catalog Manager and can be used for Smart+ or Manual Catalog Ads at any time; the Active column switches certain videos on or off [M]. Deleting a video in Catalog Manager does not affect active campaigns where it was uploaded, but removes it from the creative library [M]. Catalog video reporting tracks Cost, CPC, CPM, Impressions and Clicks, and for Smart+ Catalog campaigns the step of selecting Catalog video in reporting can be skipped [M].

If a catalog has no Product Videos linked, it can use template videos; they are not needed when it already links to Product Videos, and each catalog can have at most 20 video packages at a time [M]. Generated template videos appear in the Video templates tab [M]. Dynamic Templates offer Smart Template, Standard Video or Beat Sync; custom templates must be in Lottie file format, can be uploaded to TikTok as a zip file, and templates made in Adobe After Effects can be uploaded with the TikTok AE Creative Plug-in [M]. Auto Template is available only to select customers and is rolling out over time [M].

Creator videos can also feed the catalog. With Video Shopping Ads with Catalog for TikTok One, you select up to 1,000 products from the catalog for the creator videos; with Auto-sync ads to product catalog on, submitted creator videos sync to Catalog Manager (Videos page, Your videos) with products linked automatically [M]. Requesting edits to a creator video pauses its sync; click Sync to catalog when you are satisfied [M]. This ad type supports in-feed ads only, not Spark Ads from any account type, and a project needs Creative distribution set to In-feed ads and Product type set to Physical product [M]. To start it, create a Sales campaign, select Catalog, and under Ad format choose Catalog video and your videos [M].

#### Linking and sharing a catalog
- The catalog and the pixel or app must be owned by the same Business Center account; a partner can be granted access to your Business Center to share catalog and pixel or app access [M].
- Only Business Center Admins can share or assign catalog access, and the Business Center must contain at least one catalog first [M].
- A partner with the Ad promotion role can create ads in Ads Manager only with the shared catalog [M]. Members may share a catalog only with a Business Center owned by their partners, and partners cannot share it onward to a third-party Business Center [M].
- A catalog assignment cannot be edited once its campaign is saved or active; to change items for an active or saved campaign, edit products in the existing catalog rather than assigning a new one [M].
- For iOS 14.5+ dedicated App Installs or Catalog Sales campaigns there is a limit of 15 campaigns per iOS app; the help pages recommend reusing your existing Ads Manager account and using one account and no more than 2 or 3 in total [M].

#### Catalogs through store platforms and Storefront
Several store platforms can connect a catalog without feed work. Cafe24 setup can create or link the TikTok For Business account, install the pixel and sync the catalog in one step, with no website code changes [M]. The Mercado Shops integration connects data without website code changes [M]. For Shoplazza you need Admin permissions on the ad account, catalog and pixel; only one product can be chosen at a time when adding products, and the market location cannot be changed once confirmed [M]. Storefront syncs multi-variant products (sizes or colours) [M]; TikTok recommends at least 2 organic videos per synced product, posted at least once every two days [M]. After a Storefront is disconnected, earlier reporting stays in Ads Manager but no new data is captured, and its products are no longer shown on the TikTok profile or eligible for short videos and LIVEs [M]. Partner commerce is covered further in 2.12.

#### Common mistakes
- Skipping a refresh after a pause in a scheduled feed [M].
- Editing an auto-generated product and then wondering why it no longer updates [M].
- Trying to assign a different catalog to a running campaign instead of editing products in the existing one [M].
- Owning the catalog and the pixel in different Business Centers, which breaks matching (2.4) [M].

Sources: F21, F22, F23, F24, F25, F26, F27, F32, F33, F34, F35, F36, F48, F52, F59, F60, F61, F62, F63, F64, F73, F76, F77, F78, F99, F100, F101, F105, F106, F107, F108, F110, F111, F112, F113, F114, F115, F116, F117, F118, F119, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F131, F132, F133, F134, F135, F136, F137, F138, F140, F141, F145, F149, F150, F151, F166, F167, F177, F181, F183, F219, F224, F225, F230, F240, F241, F253, F254, F255, F258, F259, F260, F261, F262, F263, F273, F274, F275, F292, F294, F295, F296, F298, F299, F300, F301, F302, F305, F306, F307, F308, F309, F311, F312, F316, F317, F318, F319, F393, F394, F396

### 2.4 Match rate, diagnostics and issues

#### What the match rate is
The [**match rate**](14-glossary.md#match-rate) is the share of shopper events that TikTok can tie to an item in your catalog. Formula [M]:

catalog match rate = events matched with content IDs / all events with content IDs

The pages give one example: 600 matched Add to Cart events out of 1,000 shared give a 60% Add to Cart match rate [M]. A second example [I]: your site sends 2,000 Purchase events with content IDs in a week, and 1,860 of those IDs exist in the catalog. The rate is 1,860 / 2,000 = 93%. The 140 unmatched purchases are the ones TikTok cannot connect to any item, so they cannot help it learn which products to show.

Why it matters [I]: product recommendations, retargeting and product-level reporting all work by looking up the event's product ID in the catalog. An unmatched event is a lookup that returned nothing. The help pages say to keep the catalog match rate above 90% for optimal Video Shopping Ads performance, and elsewhere to aim for an event match rate approaching 100% [M]. They also warn that unresolved event or catalog issues may stop products from being displayed to your audience [M]. The pages used here do not say how performance changes as the rate falls below 90%.

Conditions to know:
- Since 31 May 2024 the rate in Catalog Manager is calculated for the catalog's origin country [M].
- Several catalogs on one pixel or app lower each catalog's match rate (stated in 2.1). Example [I]: a pixel sends 1,000 Add to Cart events; 600 are for items in catalog A and 400 for items in catalog B. Each catalog, checked alone, appears to match only a part of the events. Keeping all items in one catalog avoids this (2.1).
- Match rates do not show if the pixel or app has passed back no events in the past 7 days [M].

#### Why events fail to match, and the fix
| Cause | Fix |
|---|---|
| The catalog and the pixel or app belong to different Business Center accounts | They must be owned by the same Business Center account; a partner can be given access to share them [M] |
| The catalog lacks items the pixel or app sends events for | The catalog must contain those items [M] |
| No product source, or one not updated | Connect a product source with products updated daily [M] |
| Events lack content_ID, quantity, price, currency or value | Send all five parameters with events [M] |
| Several product IDs in one content_ID separated by commas | Do not separate multiple products with commas [M] |
| Content ID format differs from the catalog's | Pass Content ID in the same format as the catalog [M] |
| Events built with Event Builder | They send no parameters; only Custom Code events, Events API and partner integrations support them [M] |
| Items split across several catalogs | Keep all products in one catalog [M] |

#### How to diagnose, step by step
1. In Catalog Manager, open Event Sources: the affected events are listed there [M].
2. Export the content IDs that do not match the catalog from the connected pixel or app, and compare them with the catalog's IDs [M].
3. Export the events without a content ID, to find pages or buttons whose code never sends one [M].
4. Fix the cause using the table above, refresh the feed if items were missing (2.3), and wait for new events: the rate is computed from events, so it moves only as new events arrive [I].
5. Optionally enable additional match keys, which raise the chance that a user event matches a TikTok ad; they are not used for attribution when the user opts out of tracking [M].

Worked diagnosis [I]: the catalog uses "SHIRT-RED-M" but the site sends "shirt_red_m". The IDs are different strings, so every event for that shirt is unmatched. The fix is to make the site send exactly the catalog's value (or change the catalog), not to add a second catalog.

#### Enhanced Catalog Review (ECR)
Enhanced Catalog Review is turned on by default for a newly created catalog [M]. It turns off automatically when available products fall below a set threshold of total products, shown by a notification prompt in Catalog Manager [M]. To turn it back on, resolve the Unavailable products with issues using the diagnostic dashboard, and check that newly updated products follow ad policy to reduce unavailable issues [M]. The threshold itself is not stated on the pages used here.

#### Reading the Catalog Product Performance report
This report breaks results down by product. It needs dimensions that identify products: product ID, product name, product image, catalog ID, catalog name and SKU ID [M]. Attribution metrics include view-through (VTA) and click-through (CTA) conversions, complete payment and complete payment total value; page event metrics include add-to-cart and view content counts and values [M]. Purchases are counted by each product's purchase occurrence, so product performance reporting must not be compared directly with campaign-level reporting [M]. Example from the pages: the report shows 2 purchases of product C and 1 purchase of product D [M]. The product-level report uses what the buyer eventually purchased, so its products may differ from those featured in the ad [M]. You also need access to the product-level report to check ROAS there [M].

Interpretation [I]: if one order contains products C, C and D, the product report shows 2 for C and 1 for D, while the campaign report shows one purchase. Neither is wrong; they count different things.

#### Common mistakes
- Looking only at the overall rate and not at each event type [I].
- Fixing the catalog when the problem is the event code, or the reverse [I].
- Comparing product-report purchases with campaign purchases [M].

Sources: F2, F49, F50, F139, F140, F141, F142, F143, F144, F145, F154, F155, F174, F175, F176, F233, F234, F235, F236, F238, F320, F324, F325, F326, F327, F339, F340, F341, F343, F348, F350, F351, F352, F353, F354, F157, F158

#### Event parameters and the content_id spelling
Match rate (how many website or app events can be linked to catalog items) depends on the event sending the same product ID that the catalog holds. Three details from the help pages [M]:
- Avoid unnecessary symbols and spaces in content_ID values, so they equal the catalog IDs exactly.
- The attribution_share parameter is set by the advertiser per conversion event, typically between 0.0 and 1.0.
- Supported currency codes run alphabetically in three blocks on the parameters page: AED to GBP, GTQ to PHP, and PKR to ZAR. The full codes are on that page.

The platform's pages disagree on the parameter name. The "about parameters" page says the name must be content_ids with an "s", whether one ID or an array is sent. The page "how to troubleshoot catalog match rate issues" says it must be spelled content_id, not content_ids. No page found resolves this, so check which name your own event setup and the diagnostics page accept before relying on either [M].
Sources: F1052–F1056, F1154, F1155

#### Purchase counting in reports
The catalog product performance report counts purchases by each campaign's purchase occurrence [M]. Page-event metrics include complete payment, initiate checkout and page view counts and values [M]. In Shop ads reporting, a purchase is not double counted because it appears once under each metric [M].
Sources: F1047, F1158, F1162

### 2.5 Travel, Automotive and Streaming catalogs

Three industries have their own catalog types, with different fields from a shop catalog. In every case the same logic holds [I]: each item needs a unique ID, the website or app must send that same ID in its events, and images and videos must meet minimum sizes. Only the field names change.

#### How the three setups differ
| | Travel | Automotive | Streaming |
|---|---|---|---|
| Industry choice when creating | Flight, Hotel or Destination (beta) [M] | Auto - Inventory or Auto - Model [M] | Not stated in the pages used |
| Ways to add items | Manual, Data Feed Schedule, Upload File, Import from Google [M] | Manual, Data Feed or File Upload [M] | Manually Add, Data Feed Schedule or Upload File [M] |
| Permission to create | Admin-level Business Center access is stated for all Catalog Operators on the automotive page [M] | Admin-level Business Center access [M] | Admin permissions for the Business Center account [M] |
| Ad format | Single Video, optionally with up to 10 swipeable travel cards [M] | Multi-link Carousel Card, where each image links to its own URL [M] | Singular Media Card or Media Card [M] |
| Unique item ID | hotel_id for hotels [M] | vehicle_id [M] | media_id [M] |

For all three, a CSV file upload must follow TikTok's template or it is rejected, and a data feed (a feed link refreshed on a schedule) is the recommended method for inventory that changes [M]. Travel images by URL or CSV need image links, otherwise images must be uploaded manually [M]. In manual product upload, the fields shown up front are mandatory and optional fields appear when the page is expanded [M]. The travel page adds that all catalog data must be Unicode [M].

#### Travel catalogs
Travel Ads support a Single Video format that can be paired with up to 10 swipeable travel cards [M]. Price and sale_price currency must match the catalog's default currency; use sale_price for discounts and show the discounted fare users see [M].

**Flight fields**
| Field | Rule |
|---|---|
| origin_airport | Required; 3-character IATA airport code [M] |
| origin_city, destination_city | Optional; 150 characters each [M] |
| description | Optional; 20,000 characters [M] |
| airline_company | One airline name per entry; must exactly match an accepted name [M] |
| cabin_class | One class per entry; must exactly match an accepted option [M] |
| priority | Whole values 0 through 5 [M] |
| custom_label_0 to custom_label_4 | One short message each; 500-character limit [M] |
| image_link | JPG, JPEG or PNG, at least 500x500; unique to the flight (not a thumbnail, placeholder or generic image); no watermarks, logos or overlaid text; recommended sizes 1200x628 horizontal, 640x640 square and 720x1280 vertical [M] |
| Video | Recommended vertical 9:16 [M] |

**Hotel fields**
| Field | Rule |
|---|---|
| hotel_id | Required; up to 100 characters; unique in the catalog; must match the SKU ID used as content_id in your event source [M] |
| hotel_name, brand, address | Required; 150 characters each [M] |
| postal_code | Optional; 150 characters [M] |
| loyalty_program | Accepts only listed loyalty programs; the list is longer than the portion available here [M] |
| link | If empty, the campaign's destination URL is used as the landing page [M] |
| custom_label fields | Short selling points; 20-character limit [M] |
| image_link | JPG or PNG, at least 500x500 [M] |
| Video | Recommended vertical 9:16 at 720*1280 or higher [M] |

**Destination fields (beta)**
| Field | Rule |
|---|---|
| link | Required; the landing or destination page [M] |
| address.region, destination_name | Required; 150 characters each [M] |
| image_link | JPG or PNG, at least 500x500; up to 10 additional image links separated by commas [M] |
| custom_label fields | Short selling points; recommended 20-character limit [M] |

**Travel video file specs.** Horizontal video must be 16:9 and at least 960*540 px; square video must be 1:1 and at least 640*640 px; file size must be 500 MB or less [M].

Worked example [I]: a hotel's feed row gives hotel_id "HTL-00231" and the site's booking-confirmation event sends content_id "htl-00231". The IDs differ, so the booking will not match (2.4). The fix is to send the identical string.

#### Automotive catalogs
There are two catalog types. An **Inventory** catalog lists specific vehicles for sale; a **Model** catalog lists vehicle models and variants [I, from the two industry names and their field lists]. A data feed is recommended for inventory feeds [M]. Images must be at least 500x500 px; a 4:3 ratio is recommended and 800x600 is the ideal size [M].

**Inventory fields**
| Field | Rule |
|---|---|
| vehicle_id | Required; unique item ID; up to 100 characters [M] |
| year | Required; yyyy format [M] |
| vin (vehicle identification number) | Exactly 17 characters; not required for vehicles from before 1983 [M] |
| body_style | Required; one of twelve listed values, including SEDAN, SUV and TRUCK [M] |
| state_of_vehicle | Required; New, Used or CPO [M] |
| transmission | Automatic or Manual [M] |
| drivetrain | 4X2, 4X4, AWD, FWD, RWD or Other [M] |
| fuel_type | DIESEL, ELECTRIC, FLEX, GASOLINE, HYBRID or OTHER [M] |
| condition | EXCELLENT, GOOD, FAIR, POOR or OTHER [M] |
| vehicle_type | Defaults to car_truck when not supplied [M] |
| trim | Up to 50 characters [M] |
| date_first_on_lot | yyyy-mm-dd format [M] |
| price | A cost, a space, then an ISO currency code; default currency is USD [M] |
| url | Required; an HTTP link to the external listing page [M] |
| ios_url, android_url | If filled and the app is installed, TikTok opens the app link first, otherwise the web URL [M] |
| Custom number fields | Whole numbers from 0 to 4294967295; no negatives, decimals or commas [M] |
| Dealer address | Give one full address or separate fields, not both, or an error occurs; postal code is optional [M] |

**Model catalog fields:** vehicle_id (required, up to 100 characters, can be a variant of a vehicle), model (required, up to 100), year (required, yyyy), exterior_color (required, up to 100), trim (optional, up to 50) [M].

**Event parameters for automotive ads.** None are strictly required, but all are highly recommended for better performance [M]. content_ids is a required string field holding product IDs such as SKUs; content_id must match the catalog's Vehicle ID field [M]. vin is a string of at most 17 characters and year an integer in yyyy format [M]. currency is required when price or preferred_price_range is sent, and must be identical for both [M]. Values must match those used in the catalog to get full effect [M].

Worked example [I]: a dealer sells a 2021 SUV with vehicle_id "VEH-5521" at 24,500 USD. The inventory price field reads "24500 USD" (cost, space, code), and the website's View Content event sends content_ids "VEH-5521", currency USD and price 24500.

#### Streaming catalogs
Streaming Ads support two creative formats: Singular Media Card and Media Card [M]. In Media Card the card auto-scrolls to a new card from the catalog every 4 seconds [M]. In Singular Media Card, one page says the card appears 2 seconds after the video begins and shows title name, genre and IMDb rating, while the same page also says it overlays a personalized card at 3 seconds; the page contradicts itself [M].

| Field | Rule |
|---|---|
| media_id | Unique in the catalog; up to 100 characters [M] |
| title | One title entry per streaming title; under 35 characters for Media Card, maximum 150 [M] |
| image_link | One card image per title; a direct download link, not a player or storage page such as YouTube or Dropbox; JPG/JPEG or PNG larger than 500x500 px [M]; card images need a 2:3 aspect ratio at 500x750 px or larger [M]; a source image of at least 960x960 px is recommended for best preview quality [M] |
| qid | IMDb rating and review count; the rating and review can be toggled on or off in the Card Editor [M] |
| genre | See the disagreement below [M] |
| Labels | Each title can have two custom or selling-point labels; two of six listed catalog fields can be assigned to the Primary and Secondary card labels; cutoff is 24 characters for Primary and 22 for Secondary [M] |

**Genre limit: the platform's pages disagree.** "Fields for Streaming Ads catalogs" says genres is optional with a maximum of 2 items, but its own note allows up to five; "Creative Specs for Streaming Ads" says genre is required with a maximum of 5 comma-separated values (both as of August 2026) [M]. The allowed genre list continues from LGBT through Zombie [M]. Safest course: list at most 2 comma-separated genres from the approved list [M].

**Catalog size and sets.** The catalog must have at least 5 assets or rows, and at least 10 is strongly recommended [M]. For best performance each product set should include at least 5 titles and should not be over-segmented [M]. Worked example [I]: splitting 12 titles into three genre sets of 4 titles each puts every set below the 5-title guidance; one set of 12, or two sets of 6, meets it.

**Editing limits.** After a streaming catalog is created only its name and shipping information can be changed [M]. A catalog assignment cannot be edited once its campaign is saved or active; edit products in the existing catalog instead [M]. Manually added streaming titles cannot receive additional images after saving; only uploaded videos can be replaced [M].

#### Common mistakes
- Using a storage or player link as an image link [M].
- Entering a list of genres longer than 2 because one page allows 5 [M].
- Sending event IDs that differ in case or punctuation from the feed's IDs [I].
- Putting a dealer address in both full and split form [M].
- Creating a streaming catalog with fewer than 5 titles [M].

Sources: F16, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F66, F67, F68, F69, F70, F71, F72, F105, F106, F107, F108, F109, F110, F152, F153, F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F202, F203, F204, F205, F206, F220, F221, F222, F249, F264, F265, F266, F267, F268, F269, F270, F271, F272, F284, F285, F292, F293, F294, F295, F296, F297, F298, F299, F300, F337, F338, F356, F357, F358, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F381, F382, F383, F384, F385, F386, F391, F392, F394, F395, F396, F398, F399, F400

#### Travel catalogs: field rules (flights, hotels, destinations)
Flight fields [M]:
- Up to 20 additional image links, separated by commas.
- price is written as the cost, a space, then the ISO 4217 currency code (the three-letter international currency standard), for example 250.00 EUR [I example].
- sale_price must be strictly less than price.
- airline_company and cabin_class accept only the values the page lists (the airline list is long, ending at Aeroflot).
- Internal labels: at most 100 characters each, with a label amount limit of 5000.

Hotel fields [M]:
| Field | Rule |
|---|---|
| availability | Only "in stock" or "out of stock"; anything else causes an error |
| latitude / longitude | -90 to 90 / -180 to 180 |
| base_price, sale_price | Cost, a space, ISO 4217 code |
| base_price count | One base_price per hotel_id |
| category, room_type | Only the listed values |
| star_rating | 1 to 5 |
| number_of_reviewers (in guest_rating) | 0 or more |

Destinations: destination types are words separated by commas, and each destination_id should have only one price [M].
Sources: F1067–F1084

#### Automotive catalogs: field rules
For vehicle inventory catalogs [M]:
- If the same vehicle_id appears more than once, TikTok ignores all instances of it, not just the duplicates. A feed with two rows for vehicle "V100" therefore shows neither [I from the stated rule].
- The description must not contain promotional text or links and must not be in all capital letters.
- Mileage: current mileage for used vehicles, 0 for new vehicles. Marketplace listings need more than 500 miles or kilometers.
- Vehicles marked not available are not shown.
- days_on_lot is 0 or more and should rise by one each day.
- A dealer phone number is needed for the Call button on a Marketplace listing, in a valid format with the country code.
For model catalogs, duplicate vehicle_id values are likewise all ignored, and without image links you must use the manual upload method [M].
For automotive event parameters: mileage.unit is MI (miles) or KM; mileage.value is an integer, 0 for new vehicles; content_type, if sent, must be "vehicle" [M].
Sources: F1085–F1095, F1097–F1099

#### Streaming catalogs: field rules and Media Cards
Streaming ads page details [M]:
- Titles show up to 2 lines and are truncated after 35 characters.
- Genre values must come from a pre-approved list. The fields page says the maximum is 2 genres, but the same page also says up to five may be selected; the page contradicts itself and the limit is unresolved.
- Custom labels carry a value proposition of 1 to 4 words per title.
- The caption is cut to one line and hidden by the Media Cards once they scroll; the recommended maximum is 35 characters.
- Media Card assets: crop images to 2:3 and videos to 9:16. A crop box cannot be scaled when the chosen size is below the minimum.
- In the Singular Media Card, clicking the card opens the matching title landing page.
Sources: F1058, F1096, F1129–F1132, F1140, F1141

### 2.6 Catalog Ads and Product Shopping Ads

This sub-section covers the two ways TikTok turns a list of products into ads: ads built from a **catalog** (a product list you upload and TikTok stores) and ads built from a **TikTok Shop** (the in-app store where TikTok itself processes the purchase). The two have different setup steps, limits and status. As of December 2026 several of the shop-based formats can no longer be created the old way, so read the status note first.

#### Status note: what can still be created (as of December 2026)

The platform's help pages describe three kinds of shop ads: [**Video Shopping Ads**](14-glossary.md#video-shopping-ads) (video ads with shopping options added), LIVE Shopping Ads and Product Shopping Ads [M]. A migration page says that when the campaign objective is Sales and the sales destination is TikTok Shop, LIVE, Product and Video Shopping Ads can no longer be created, edited or duplicated; that same page says Video Shopping Ads can still be created when the sales destination is Showcase (a product list attached to a TikTok account, explained in 2.7) [M]. Another page repeats that TikTok Shop is no longer a supported sales destination for Video Shopping Ads, and existing Shop Ads campaigns move to [**GMV Max**](14-glossary.md#gmv-max) using their historical ROI as the target ROI [M]. GMV Max is the automated campaign type that optimizes a shop's gross merchandise value; 2.9 and 2.10 explain it in full.

What this means for the reader [I]: the Product Shopping Ads steps below describe the format as the help pages still document it, but for a shop-destination Sales campaign the page that governs new campaigns is the migration page, and a new campaign is made as GMV Max. Catalog-based ads (next block) do not depend on TikTok Shop at all: the page on catalog ads for the app sales objective says a catalog as product source does not require setting up TikTok Shop [M].

Two more rules decide what runs together [M]:

- When the primary ad account has an active Product GMV Max campaign, existing Video or Product Shopping Ads that use the same products are paused or affected. Starting an all-products GMV Max campaign pauses any Product Shopping Ads automatically.
- For existing Full Shop campaigns the all-products toggle is off by default and products cannot be added. For existing campaigns with selected products the toggle is off, and clicking Apply turns it on, which closes the existing campaigns.

When a Product GMV Max campaign is published for specific products only, a practitioner article (a trade publication quoting the platform) says only those products' Video and Product Shopping Ads turn off [P]; see the evidence block below.

#### Catalog Ads: how a catalog becomes ads

A [**catalog**](14-glossary.md#catalog) is the stored list of your products. A **catalog ad** is an ad that draws its products from that list instead of from one hand-picked item. Creating a catalog enables **Smart+ Catalog Ads**, which show personalized creatives made from your product library [M]. "Smart+" is the help pages' label for campaigns where TikTok chooses more of the settings itself [I]. A variant, Video Shopping Ads with Catalog for TikTok One, is available only to select customers and regions through a TikTok sales representative [M]. The catalog feature exists only in launched markets that have Video Shopping Ads (Catalog) capabilities [M], so a catalog can be valid and still unusable in a market without that capability.

How the campaign works, step by step, according to the help pages [M]:

1. Create the catalog (see 2.3) and, if needed, a [**product set**](14-glossary.md#product-set), a filtered subset of the catalog. A product set filter can, for example, keep products matching at least one of several listed search terms (the "is any of the following" filter). A product set can default to all products during ad setup, and auto-generated catalogs can be managed in Ads Manager.
2. Add video assets. Add at least 6 videos to get the most from a Smart+ Catalog Ads campaign.
3. Videos are matched to products. With 20 or fewer products, every [**SKU**](14-glossary.md#sku) (the code for one specific sellable variant, such as one size and colour) is automatically mapped to each video. With 6 videos and 20 products that is 6 × 20 = 120 video-and-product pairings the system can try [I].
4. Choose the video source. If "Use TikTok account" is chosen, [**Spark Ads**](14-glossary.md#spark-ads) (ads that run an existing organic TikTok post) use content from authorized posts or TikTok accounts.
5. Submit for approval. After approval the campaign optimizes toward the goals you chose.

Keep the catalog healthy before spending: minimize out-of-stock products by monitoring and restocking so all products can be shown, and in a multi-product format keep the selected products cohesive, such as from the same range or complementary [M]. Mistake to avoid [I]: filling a product set with unrelated items and expecting the system to find the buyer for each; the page's advice is the opposite.

If the catalog has no suitable videos, a template video can be generated, but only when at least 20 approved and active products exist [M]. Dynamic templates create video effects, music and stickers from product details [M]. Custom and external video templates are no longer supported [M]. A separate page lists five main steps for creating Dynamic Showcase Ads; the step list itself is not in the material available here [M].

#### Interactive add-ons and product order

Interactive add-ons are product tiles shown along the bottom of a video ad [M]. They can display up to 20 products, and the tiles use a 546 px space along the bottom of the ad [M]. With the Dynamic add-on, TikTok picks the add-ons people are most likely to engage with; Smart+ Catalog Ads campaigns select the add-on automatically [M]. The order of featured products can be changed with the Specify Products selection at ad level [M]. Decision this drives [I]: if you care which product appears first, you must specify it; if you do not, Dynamic lets the system rank.

#### Parameters and measurement that Video Shopping Ads (Catalog) need

A parameter is a labelled piece of data sent with a tracking event (for example a purchase) so TikTok knows which product the event was about [I]. Two are required for Video Shopping Ads: content_type, which must be "product" or "product_group", and contents, which must be an array of objects [M]. "Array of objects" means a list in which each entry is a small record describing one product [I]. The help pages in this set do not list the fields inside each object.

Full integration with Video Shopping Ads (Catalog) requires adding three postback events to the mobile measurement partner, the third-party tool that reports app events back to TikTok [M]. The help page names the events; the names are not in the material available here.

Related field notes from the travel and streaming catalog pages (covered in 2.5) [M]: recommended flight video resolution is at least 720 × 1280 pixels and bitrate at least 516 kbps; a hotel can have at most 3 category values, separated by commas, and at most one loyalty_program value; streaming genres must come from an allowed list that starts with Action and runs through Horror; the call-to-action button for streaming ads is chosen from a menu in Ads Manager; a hybrid approach (CSV upload plus manual upload) is recommended when video assets are not in hosting-link format but product details should be bulk uploaded.

For stores on the Cafe24 platform, one page says Browser and Server tracking must both be chosen to track the Complete Payment event with NaverPay [M].

#### Product Shopping Ads (PSA)

**Product Shopping Ads** show a shop's products as image-led ads, not a video. Creation steps from the Ads Manager help page [M]:

1. In Ads Manager choose Product Shopping Ads as the Shop Ads type.
2. In "Product source details" click Select a TikTok Shop and pick the shop.
3. Choose products: "All products" or "Specific products". With Specific products you can choose up to 50 products from your shop in Ads Manager. The Seller Center app page says Specific Products lets you manually select up to 300 products. The two limits come from different tools: 50 is the Ads Manager page, 300 is the Seller Center app page [I]; for the Tokopedia placement the Ads Manager page also gives 300.
4. Choose an optimization goal: Gross revenue, Purchases or Clicks.
5. Remember that each ad group can contain only one Product Shopping Ad.

Behaviour rules [M]: chosen products appear only while they are available. Ads for out-of-stock products pause automatically and resume when the product is back in stock. Product Shopping Ads are available only in the listed countries, including Indonesia and the United States (the full list is not in the material available here).

[**Gross revenue**](14-glossary.md#gmv) as an optimization goal means the system bids for the highest payment value rather than the most clicks [I]; it is defined precisely in 2.8.

#### Store Promotion Ads

Store Promotion Ads are a Shop Ads type created in a campaign with the Product Sales Shop objective; select Store Promotion Ads as the Shop Ads type when creating the ad. They do not show the yellow shopping bag icon [M].

#### Product Shopping Ads on Tokopedia

Tokopedia is a marketplace that a TikTok Shop can be integrated with [I]. Product Shopping Ads for Tokopedia are limited to invited sellers. After integrating Tokopedia with your TikTok Shop, they can appear in Tokopedia Search and Recommendation placements. Creating them deactivates your Tokopedia ads platform, so you can no longer create or manage ads in Tokopedia Seller Center [M]. The minimum daily budget is USD 0.6 or IDR 6,000 [M]. Attribution is 7-day click and 1-day view: a purchase counts if it follows an ad click within 7 days or an ad view within 1 day [M]. Reporting depends on where the campaign was made: campaigns made in TikTok Ads Manager report there, while Tokopedia Seller Center campaigns keep separate reporting [M].

#### TikTok Shopping Assistant

TikTok Shopping Assistant is an on-ad assistant that answers shopper questions on materials, usage, colour, size and in-stock status. It is available only to Direct-to-Consumer (DTC) businesses, meaning brands selling straight to buyers, and only in the Sales campaign objective [M]. Setup: add the destination URL first, then toggle it on at ad level. The setting applies to new campaigns, including copied or directly created ones. To opt out, toggle it off at campaign level or contact customer support [M].

#### Prospecting versus retargeting

**Prospecting** means reaching people who have not interacted with you; **retargeting** means reaching people who already did [I]. The only audience feature in this part's pages is Shop Activity audiences, available for Live, Product and Video Shopping Ads formats [M]. A Shop Activity audience can also exclude past shop visitors so ads reach only potential new customers (see 2.7) [M]. No page in this material gives catalog-ad retargeting rules (for example lookback windows).

#### Common mistakes [I]

- Treating Specific products limits as one number: 50 in Ads Manager, 300 in the Seller Center app.
- Leaving old Product Shopping Ads running next to a GMV Max campaign on the same products; the platform pauses them anyway.
- Launching catalog ads in a market where the catalog capability is not launched.

Sources: F401–F411, F417–F423, F425–F429, F432–F433, F437, F442–F443, F445, F449–F451, F453–F473, F478, F498–F500, F504, F514, F543, F545, F609–F611, F613

### 2.7 Video Shopping Ads and Spark Ads in shopping

A **Video Shopping Ad** (VSA) is a video ad with shopping options added: the viewer can tap through to the advertised products [M]. The product list can come from a catalog (2.6), from a TikTok Shop, or from **Showcase**, the list of shop products attached to a TikTok account; Showcase products are reached by connecting the TikTok account to the ad account [M]. [**TikTok Shop**](14-glossary.md#tiktok-shop) is the in-app store where the purchase is completed on TikTok; its seller back-end is [**Seller Center**](14-glossary.md#seller-center), covered in 2.8.

#### Where Video Shopping Ads stand (as of December 2026)

With the Sales objective and TikTok Shop as the sales destination, Video Shopping Ads can no longer be created, edited or duplicated, and TikTok Shop is no longer a supported destination for them [M]. They can still be created with Showcase as the sales destination [M]. To create Sales-objective ads with a TikTok Shop as destination you create a GMV Max campaign [M]; a page on LIVE ad creative says the same [M]. One of the help pages notes that the merged Sales objective is not yet available to every advertiser and is rolling out in phases [M]. Several older pages still describe "Product Sales" and TikTok Shop as a VSA product source (for example, "select TikTok Shop as the Product Source under the Sales objective") [M]. Treat those pages as describing the format before the migration [I].

#### Prerequisites for VSA with Showcase

1. A TikTok account linked in Ads Manager with Showcase permission authorized [M].
2. A TikTok Ads account connected to your official TikTok profile or to a Business Center account. [**Business Center**](14-glossary.md#business-center) is the TikTok admin area where ad accounts, TikTok accounts and shops are stored and shared [I]. Every TikTok account linked or created through the Ads Manager flow is stored in your Business Center [M].
3. Registration in an eligible market. Showcase-based Video Shopping Ads are available to ad accounts registered in the United States, the United Kingdom, China, Vietnam, Indonesia, Malaysia, the Philippines, Singapore and Thailand [M].
4. Showcase access. For an official TikTok account linked in Seller Center, Showcase automatically shows all TikTok Shop products; a marketing TikTok account must be linked in Seller Center to join Showcase [M]. An affiliate TikTok account must create an affiliate plan to use Showcase [M]. For an account linked to an ad account, the request starts by selecting Read Products that appear on your TikTok account in User Settings; the steps differ again for an account authorized through Business Center [M]. After Showcase permission is enabled, Showcase products can be used to run ads [M].
5. For a TikTok Shop source: the shop needs to have finished Seller Center setup with at least one product available for purchase, or you get the Invalid Shop Status error [M].

The account-linking feature in Ads Manager does not support the Sales objective with TikTok Shop as destination [M].

#### Building the ad: limits and defaults

| Item | Value | Note |
|---|---|---|
| Active products per VSA | up to 20 | [M] |
| Videos per VSA ad group | up to 50 | [M] |
| Products in a Product Anchor Link ad | 1 to 20 | [M] |
| Default call-to-action | product anchor link | [M] |
| Active video creatives per ad group | about 3 to 5, same budget | recommended [M] |

Product choice: advertise a mix of products at different price levels, and in a multi-product format pick products that belong together, such as the same range or complementary ones [M]. The same video post can be paired with different products in different ads [M]. An existing video used as a VSA asset links to the products chosen during ad creation, which can differ from the link on the organic post [M]. When testing several caption variations you can choose the "Show through ads only" mode [M].

#### The "All products" setting

At ad-group level, Video Shopping Ads can use "All products" to include every shop product automatically; it may not be available to every advertiser yet [M]. Impressions are spread across three groups: the chosen videos, the chosen product images, and images of every available product in the shop. With specific products, impressions are spread only across the chosen videos and chosen product images [M]. Reading [I]: the setting trades control for reach; the shop-wide product images take part of delivery. The pages give no split percentage.

#### Budget, bidding and learning time

- Bid strategies: highest gross revenue or cost cap, chosen by preference. Highest Gross Revenue or Maximum Delivery bidding maximizes sales automatically at the set budget [M].
- Run on a daily budget for at least 7 days [M]. The GMV Max pages separately say that, for a new TikTok Shop using Max delivery, you run 5 to 7 days with a set daily budget and may then switch to Target ROI for steadier ROI. The two periods apply to different campaign types: 7 days minimum for Video Shopping Ads, 5 to 7 days for GMV Max Max delivery [M].
- First time advertising a product with VSA: budget at least 50 times the target CPA (cost per acquisition, the cost you accept for one purchase) for the ad group [M]. Worked example [I]: target CPA US$12 gives a minimum budget of 50 × US$12 = US$600 for that ad group, spread over the run. Why: the system needs enough purchases to learn which video and product pairings convert, and a budget of a few multiples of CPA yields too few events to learn from [I].

#### Targeting

Geo-targeting for TikTok Shop Video Shopping Ads is limited to the shop's selling location. Available demographic targeting: location, gender, age group and language [M]. For the audience, set age targeting to 18+ to keep audiences broad and convert best; people under 18 cannot buy from TikTok Shop [M]. A marketing account must be in the same region as the shop [M]. TikTok Shop is available in 11 countries: Indonesia, Ireland, Malaysia, Mexico, the Philippines, Singapore, Spain, Thailand, the UK, the US and Vietnam; a different page says TikTok Shop Ads are automatically available to advertisers in 15 listed countries, and the sales destination pages say availability depends on the advertiser's registration country [M]. The 15-country list is not in the material available here; the two counts measure different things (shops versus ads) [I].

Shop Activity audiences work with Live, Product and Video Shopping Ads. One option excludes past shop visitors so ads reach only potential new customers [M].

#### Spark Ads in shop ads

A **Spark Ad** uses an existing organic TikTok post (yours or an authorized creator's) as the ad, so the post keeps its likes and comments [I]. In shop ads [M]:

1. Spark Ads in Video Shopping Ads need a Product Sales campaign with a TikTok Shop product source (the pre-migration wording; see the status note above).
2. At ad level choose "TikTok post" as the video source to use an existing post, or enter a video code to use one post.
3. Link the TikTok Business account with Ads Manager. Business Center members need permission to access the TikTok account. Videos published from Ads Manager need a linked TikTok Business account or a TikTok account authorized through Business Center.
4. Pick one product link or several. The ad caption should be final at creation. Videos can also be uploaded or created in Ads Manager as Spark Ads creatives.
5. During promotion the video's privacy status is fixed, but "TikTok Ads Only Mode" can be turned on.

A shop's Official Account can be used for Video and LIVE Shopping Ads, and existing posts from an authorized account can be a video source for Shop Ads [M]. A shop ad needs a TikTok Shop or Showcase connected to an ad account [M]. The platform recommends starting with existing videos that already convert organically, run as Spark Ads, and adding the TikTok Shop Product Link (orange cart) to all relevant videos [M].

Platform-reported Spark Ads results versus non-Spark Ads: completion rate +30%, engagement rate +142%, conversion rate (CVR) +43% and CPM (cost per 1,000 impressions) -4% [M]. The page does not state the test population, market or period, so treat these as direction, not a forecast [I].

#### Affiliate videos in Video Shopping Ads

An **affiliate** creator promotes a seller's products for a commission. To use an affiliate's video as an ad [M]:

1. The creator must authorize the video (details in 2.8). If a video is missing, they must turn on affiliate creatives authorization in Creator Center in the TikTok app.
2. In the ad, choose the "Affiliate post" video source to see authorized videos; you can search by post ID. If the video is not listed, use the "TikTok post" source and enter the video code from the creator.
3. Video codes are added with +Authorized Posts; you can use as many codes as you like.
4. If the shop is missing from the dropdown, assign your email as a full-access member of the advertiser accounts, shops and TikTok accounts in Business Center.

A post that loses its product link after the collaboration ends keeps running until the video code expires [M]. A page describes affiliate posts as a Shop Ads video source under limited testing [M].

#### Keyword expansion

Keyword expansion lets TikTok widen the search terms your shop ads can match [I]. It works only with Video Shopping Ads and Product Shopping Ads. Keywords are set at ad-group level, so group products with care. Negative keywords are not currently available for Shop Ads. It is available to all advertisers in the US and South-East Asia (SEA), with a slow rollout to other locales. Only the Seller Center shop owner can see search analytics for the shop, and Keyword Ranking in Seller Center shows popular or trending keywords [M].

#### Creative testing

Test both LIVE creative and video creative for TikTok Shop ads, and redesign videos made for LIVE ads that perform poorly or do not match the products promoted in the LIVE [M].

#### Common mistakes [I]

- Following an older page that tells you to choose TikTok Shop as the VSA source after that destination was retired.
- Setting a tiny first budget: below 50 times target CPA the learning is thin.
- Choosing "All products" without noticing that some impressions go to shop-wide images.
- Using a creator's video without the authorization or code, so it is missing from the list.

Sources: F412–F416, F430–F431, F434–F441, F446–F448, F450–F451, F471, F474–F480, F483–F490, F501, F504–F508, F515, F520, F527–F539, F541, F543, F550, F560, F572, F577–F586, F607–F608, F612, F616–F617, F620–F625, F627, F669–F670, F695, F708, F710, F712, F717, F722, F587

#### Video Shopping Ads: add-ons, Spark Ads and budgeting (further rules)
- Display cards are 750 px wide and 421 px tall and sit at the bottom of the ad [M].
- Spark Ads (ads that boost an existing organic post) in Video Shopping Ads: the "Only show in ads" checkbox is under Ad settings and keeps the post out of organic placements; it needs TikTok app version 21.3 or later [M].
- Best-practice settings for Video Shopping Ads with TikTok Shop [M]: at least 3 to 5 creatives per ad group; optimize for Gross revenue or Purchases; choose age 18 or older for enhanced audience expansion; keep audience size Fairly Broad or Balanced.
- Sale-day plan [M]: start at least two weeks before a mega sale day and scale budget gradually, for example 30% per day. Example [I]: 100 USD on day 1 becomes 130, then 169, then about 220 USD.
- Cold start [M]: set CPA (cost per action) 20 to 30 percent above the intended CPA. Example [I]: intended 10 USD becomes 12 to 13 USD.
- For highest gross revenue ad groups, review the previous 7 days of ROAS (return on ad spend, revenue divided by cost) on a rolling basis each week before changing budget [M].
- For LIVE Shopping Ads, use the Available audience estimator to check the pool is large enough [M].
- Keyword expansion is set at ad group level, and ads may still run while keywords are in review [M].
- Eligible Indonesian sellers can choose Tokopedia placement in ad group settings [M]. Store Promotion Ads are available only to invited sellers as of December 2026 [M].
Sources: F1049, F1057, F1066, F1104–F1110, F1128, F1139, F1156, F1157, F1159, F1160

### 2.8 TikTok Shop ads and Seller Center

[**Seller Center**](14-glossary.md#seller-center) is the seller's back-end for a TikTok Shop: products, orders, affiliate settings, finance and an Ads tab live there. Ads Manager is where campaigns are built and reported. The two have to be linked through accounts and permissions, and most failures at launch are permission or linking failures, not ad-settings failures [I]. This sub-section follows the chain: seller account, shop, official account, Business Center, ad account, authorization, then money (commission, savings, payment) and reporting.

#### Seller registration and shop prerequisites

To register as a seller you need a valid phone number or email not already used for another TikTok Shop; the seller must live in the country chosen for the shop; the password must be 6–20 characters and combine numbers, letters and special characters; politicians cannot become sellers [M]. Verification requirements differ by market [M]. If you have no shop, create one at seller.tiktok.com before setting up Shop Ads [M]; the Create a new TikTok Shop option also appears when adding a shop from Business Center if none exists [M]. Before creating ads the shop must finish Seller Center setup and have at least one product available for purchase [M].

#### Official account, Organization Account and marketing accounts

- Only one official account can be linked to a TikTok Shop. Once linked, the shop name becomes the account nickname, and products uploaded to the shop appear on the account's store page automatically [M].
- You can connect up to four more TikTok accounts for marketing, in addition to the official account [M].
- An **Organization Account** is a business-type TikTok account for sellers, available only in certain regions. Creating one needs a Seller Center account with a submitted qualification document (an individual seller submits a passport or other ID document). A newly created Organization Account links to the TikTok Shop automatically. To link an existing one it must exist and not be already linked. Once linked, it automatically gets permission for e-commerce, LIVE and videos [M].
- After an Organization Account update is final, the account cannot go back to a Personal or Business Account, though it can be unlinked from the shop. In Seller Center the Official account tab has an Update now button for this update [M].
- To set up a Business Page the account must be a Verified Business Account without TikTok Shop enabled [M].
- If "Authorize now" appears in Seller Center, your official account has not granted full ad permissions to another Business Center account; clicking it grants them. Scanning the QR code in the TikTok app gives a newly connected account permission to access the Business Center connected to your shop [M].

#### Three ways to connect a shop to an ad account

According to the help pages a TikTok Shop can be connected for advertising by [M]:

1. Requesting access in Business Center.
2. Linking a TikTok account with authorized Showcase permission in Ads Manager.
3. Connecting ad accounts in Seller Center.

**Requesting access in Business Center** [M]: you need Admin access for your Business Center account and the shop's shop code. The request is emailed to the shop owner and any administrators or advertising managers; once approved the shop is connected. Only add people you know to your Business Center or shop accounts.

**Adding a shop from Business Center** [M]: you need admin access in Business Center and admin access to the shop; choose the shop and click Start setup in Seller Center. A shop can be linked to only one Business Center, though access can be shared with other Business Center accounts. To add a partner you need their Business Center account ID. Adding members or partners requires admin access in both Business Center and Seller Center, and they can access the shop only with the permissions chosen at assignment. In Seller Center, add a member through Ads tab, Account Management, Manage Members and grant permissions to the ad account, shop and TikTok account [M].

**Where to find the Ads tab** [M]: in Seller Center find Shop Ads in the left-hand menu; US sellers first click Marketing (Marketing, then Ads). To see the Ads tab, log in with an email that has Shop Owner, Admin or Advertising Manager permission. To connect an existing Business Center from Seller Center, your login email must currently have admin access to it.

Troubleshooting table [M]:

| Symptom | Cause given by the help pages | Fix |
|---|---|---|
| Invalid Permissions in the Ads tab | Login email lacks admin permission | A Business Center admin grants admin permission to that email |
| Invalid Shop Status | Shop has not finished setting up to sell | Finish Seller Center setup; have at least one product available |
| Shop missing from the Ads Manager dropdown | Email not a full-access member | Assign your email as full-access member of the advertiser accounts, shops and TikTok accounts in Business Center |

#### GMV Max authorization and the primary ad account

[**GMV**](14-glossary.md#gmv) (gross merchandise value) is the total value of goods sold. [**GMV Max**](14-glossary.md#gmv-max) is TikTok's automated shop campaign type that optimizes it (2.9, 2.10). It needs an ad account that the shop has explicitly authorized. Rules from the help pages [M]:

- Only one ad account at a time can have access to GMV Max ads for a shop; authorizing a different account ends GMV Max campaigns on the original account. One ad account can be the primary ad account of more than one shop, and can request GMV Max authorization for more than one shop.
- The ad account used must be the shop's primary ad account as assigned in Seller Center. Setting it as primary shows its GMV Max data in the Seller Center Shop Ads tab.
- The GMV Max ad account, TikTok accounts and shop must all be in the same Business Center.
- Requesting authorization needs Ad promotion permission for that shop, and admin access to Business Center or Seller Center. In Seller Center, a GMV Max account is added from "GMV Max account" under "Authorization needed".
- A request stays Pending until the shop owner approves it. The owner can change or remove the authorization at any time in Business Center or Seller Center.
- The authorization status can be checked in either tool. A seller running GMV Max for their own shop completes it in Seller Center or Business Center; for a shop you do not own, request authorization from its owner.
- Creating a LIVE GMV Max campaign in Seller Center needs Admin or Ads Tab permission.
- With the Promote tool (TikTok's in-app boosting), the shop must be connected with Promote and Business Center first, and the Promote account must be the shop's official account. Only videos featuring TikTok Shop products can be promoted for product purchases; a LIVE needs at least one shop product at the start of or during the LIVE.

**LIVE with a non-official TikTok account** [M]: the ad account must be bound to the specific shop being promoted. The advertiser's representative requesting exclusive authorization needs Admin access in Business Center. A TikTok account can grant exclusive authorization to only one Business Center at a time; a new approval overrides the previous one. Creators can revoke it at any time in the TikTok app; revoking the Business Center link immediately pauses active campaigns. When an advertiser authorizes an agency, the agency's Business Center handles the whole process.

A single practitioner article says only the primary shop-linked ad account can launch GMV Max shop ads [P]; the help pages above say the same.

#### One-click GMV Max campaign creation

Some shops can have campaigns created automatically from registered products [M]:

- Requirements: a registered, approved TikTok ad account linked to the shop; a valid payment method with enough balance; and products that have passed review.
- More than 400 qualifying registered products produce multiple auto-created campaigns.
- Registration methods: online registration (select up to 50 products individually, each with its own discount); online bulk registration (the same discount for up to 30,000 products at once); or file upload with a template that also fills campaign details per product.
- To keep the basic platform campaign benefits, the GMV Max campaigns must stay active and record ad spend.

Example [I]: a seller registers 60 products. Individual online registration allows at most 50 at a time, so the seller either does two rounds or uses bulk registration with one discount for all 60.

#### Shop ads in the Seller Center app (Product Shopping Ads, Tokopedia sellers)

Creating Product Shopping Ads in the Seller Center app needs Main Administrator or Advertising Manager permission. Link your Tokopedia seller account to your ShopTokopedia seller account first, then link ShopTokopedia to your TikTok Ads Manager account. Minimum campaign budget: IDR 6,000 or US$0.6. Bidding goals: Target ROAS and Target CPA; Target CPC is not available in the app and must be set in Ads Manager Desktop. Create at least one always-on ad group with all products to maximize visibility. Ads for out-of-stock products pause automatically [M]. Target ROAS means a target for revenue divided by spend; Target CPA means a target cost per purchase [I].

#### Affiliate creatives, authorization and commission

[**Commission**](14-glossary.md#commission) is the percentage of a sale paid to a creator (an "affiliate") who promoted the product. Sellers can use affiliate creators' videos as ads, which adds a second commission layer. What the help pages say [M]:

**Two ways a creator authorizes a video**

| | Mass authorization | Video code authorization |
|---|---|---|
| Scope | One setting covers all the creator's affiliate posts | Each post gets its own unique code to share with sellers |
| Where turned on | Creator Center privacy settings / TikTok Shop Creator Center in the TikTok app | Settings menu of each affiliate post in the TikTok app |
| Product link rule | A post with a product link can feature it only for the seller who listed the product | Not stated |
| When ads pause | Creator turns mass authorization off, the collaboration expires, or the post loses its organic product link | Ads keep running until the video code expires |
| Commission | An order from an ad using the post may still generate creator commission; for mass authorization, commission may be paid on the GMV | Commission may not be paid on GMV under other authorization methods, but sellers may still owe commission on sales from ads that use an affiliate video |

Other rules [M]: authorization can be for all affiliate videos and sellers, or per video with a code. Turning an individual code on or off does not change all affiliate posts, and account-level authorization does not change individual codes. A creator with mass authorization on must still share video codes for posts with no product link, or with a product link but no affiliate collaboration. Sellers may use affiliate videos for Shop Ads only when the videos promote their own products. Creators can turn authorization on or off at any time. Commission rules apply however the creative was authorized, and changing product links does not remove commission if the ad's products have active affiliate plans. Sellers set and change affiliate commission rates in Affiliate Center. The Active Ads label can appear only when the seller has not opted out; to stop it, contact your sales representative or submit a support ticket [M].

The affiliate creative commission is based on qualified GMV from affiliate videos used in ads. For creator-run Showcase ads, the Standard Commission rate applies to affiliate GMV [M].

**Setting up a Shop Ads commission rate** [M]: only invited sellers can use this setting. It requires an Open or Target Collaboration in Seller Center (an open collaboration can include up to 50 products). The rate can be set between 1% and 80%. If it is on, creators get a custom commission on orders from ads; if off, they earn the standard commission on orders from ads. Each product can have a standard rate and a separate Shop Ads rate. For an open collaboration the minimum Shop Ads rate is 30% of the Standard rate: with a 10% Standard rate it cannot go below 3%, and with 20% it cannot go below 6% [I]. This minimum applies in all regions except Mexico and Brazil. If you have no affiliate benchmarks yet, the platform suggests starting at 10% and lowering it to 5% or 1% as TikTok Shop GMV grows. For official account holders, commission rates are toggled on by default in LIVE GMV Max campaigns. For ads with commission savings, author and product name cannot be changed but promotion day, budget and ROI can.

**Affiliate cost optimization** [M]: the system estimates affiliate cost from the average affiliate commission rate of the selected products over the past 14 days. It targets ROI, not commission cost alone; lower-commission creatives are favoured only when expected to perform similarly. Worked example [I]: if three selected products had average commission rates of 8%, 10% and 12% over 14 days, the estimate is about 10% of sales; a creative that needs a 5% rate is preferred only if its expected ROI is similar.

#### Commission Savings via GMV Max

**Commission Savings** reduce the commission charged on orders from eligible GMV Max campaigns [M]. Facts:

- Only GMV Max campaigns can be eligible, and only when the ROI and budget requirements are met. Availability varies by seller, region and rollout; check what your Seller Center page shows.
- Needed: an active TikTok Shop and a connected ad account; registering for the savings program is not required. Once a campaign is eligible, the reduction applies automatically to its orders after publishing.
- Changing the campaign products causes the offer and requirements to be recalculated.
- Best practice: keep campaigns always on, and avoid pausing or underfunding them.
- To verify: Seller Center, Finance, Transactions, Order Details for an eligible order.

The exact percentage and the ROI and budget thresholds are not given in the material available here.

#### Coupons and net sales

The GMV Max coupon page says that if Net Sales Access needs approval, the shop owner or an account admin may have to approve first, and coupon cost details can be viewed in Seller Center finance and transaction records where available [M]. The pages say nothing more on net-sales campaigns here.

#### Paying for ads and reporting

- **GMV Pay** lets you pay for ads out of sales proceeds. It can be set up in Ads Manager or Seller Center, needs a Seller Center login with Finance Specialist permission, and the same email must be signed in to both Business Center and Seller Center [M].
- **Gross Revenue (Shop)** is the amount people pay for attributed products, but TikTok's pages word the treatment of platform discounts two ways. The gross revenue page (August 2025) gives the Ads Manager formula as customer payment minus sales taxes plus platform price discount, and the Product GMV Max reporting page (November 2026) words it as minus sales taxes, plus product discounts. The shop ads reporting page (August 2025) and the Maximize Net Sales page (November 2026) word it as less sales taxes and product discounts from the platform, that is, discounts removed [M]. No page reconciles the two readings and neither is settled here [I]; check how your own report defines the figure before comparing it with another [I]. Seller Center GMV is the customer payment [M]. Illustration [I]: if a buyer pays US$54 including US$4 sales tax, the tax part is excluded, leaving US$50 before further discount adjustments.
- Gross Revenue optimization requires a shop connected to your ad account; choose TikTok Shop as the product source; a published campaign appears in the Shop Ads column of the Campaign tab [M].
- Shop Ads reporting is viewed in Ads Manager: Custom Columns, then switch to Shop Ads. Est. affiliate commission (Shop) is available only to invited sellers with certain ad settings, is an estimate that can differ from the final payout shown in Affiliate Center, and is unavailable under other settings even though commission may still be incurred [M].
- A shop-ad ROI is sales divided by ad spend; an ROI of 5 means US$5 of sales per US$1 spent [P]. Example [I]: US$200 spend at ROI 5 gives US$1,000 of sales.
- Time zones: ads can be scheduled in the local timezone or a target-market timezone; scheduled times are converted to the Business Center account timezone, with Daylight Saving Time handled automatically [M].
- Product-level report: a missing ROAS metric is explained on a troubleshooting page, but the cause is not in the material available here; ad groups with Showcase as product source and campaigns with multiple ad groups each having more than one ad format are not affected [M].

#### Legacy: TikTok Storefront

A Storefront needs at least 1 synced product (5 to 2,000 is recommended). For US-selling storefronts the Product Link shows only to US users while the video is visible globally. Products go through a product review and a content review. Collections in the Product Showcase tab are not yet available; order follows upload order [M]. Former Storefront sellers who moved to TikTok Shop are recommended to unbind their Storefront; to keep Storefront-connected ads running after disconnecting, ask a TikTok ad sales representative to set up the Product Sales objective [M].

Sources: F424, F452, F491–F497, F510–F513, F516–F519, F521–F526, F537, F541–F542, F544, F546, F548–F557, F559–F561, F564–F568, F569–F570, F588, F591–F606, F614–F615, F618–F619, F628–F660, F661–F668, F671–F677, F679–F682, F683, F686–F691, F694, F696–F702, F705–F707, F709, F713–F716, F718–F734, F735–F736, F639–F645, F481–F482, F1170, F1170, F1173, F1182, F1183

#### Accounts, linking and Business Pages (further rules)
| Topic | Rule [M] |
|---|---|
| Organization Account | A registered company submits a business license as its qualification document |
| Trial period | Ending the Organization Account trial manually permanently converts the TikTok account; it can be ended early only while in the trial |
| Linking a marketing account in Seller Center | Owner must be 18 or older; at most 10 links within 180 days; the owner has 48 hours to accept the invitation |
| Business Page | Only for a Verified Business Account, set up in the TikTok mobile app, user over 18; photo gallery holds up to 10 photos and needs at least 5 to display |
| GMV Max setup in Promote | The TikTok account must first be integrated with TikTok for Business |
| Connecting another TikTok account | Ads tab, Account Management, then Connect Account |
Other limits: ads created from a TikTok account were raised from 1,000 to 2,000 (April 2022); agencies or resellers sharing the per-app campaign limit should plan how many campaigns each gets; TikTok templates offer more than 50 templates [M].
The Agentic Hub can be browsed without logging in; downloading a solution needs a TikTok for Business account; AI Skills are downloaded and set up in your own AI agent environment [M].
Sources: F1065, F1100, F1137, F1138, F1142, F1143, F1146–F1148, F1150–F1153, F1133–F1136, F1161

### 2.9 Product GMV Max

This section covers **Product GMV Max**, the campaign type in which a seller promotes products from a TikTok Shop and lets the system run the ads. Two measures appear throughout. **GMV** ([**gross merchandise value**](14-glossary.md#gmv)) is the total value of the orders placed, before returns and fees are taken out [I]. **ROI** (return on investment, as the help pages use it for this campaign) is GMV divided by ad cost [I]; the platform's own recommended-ROI formula, shown below, is built exactly that way [M].

#### What Product GMV Max is and does

[**GMV Max**](14-glossary.md#gmv-max) is the platform's automated shopping campaign type. In a **Product GMV Max** campaign you choose the products, an ROI target and a daily budget, and the system decides where and how to show them. It can run shoppable ads in the TikTok feed, in search, in the TikTok Shop Tab and on the TikTok Ad Network (the platform's network of outside apps and sites that show TikTok ads) [M]. Any product can be promoted, whatever its starting GMV or the amount of creative it already has [M].

The campaign also changes how sales are counted. While it runs, every order for the chosen products is credited to GMV Max, whether the order came from an ad, organic content or an affiliate post [M]. GMV from products you did not choose to promote is not counted as GMV Max GMV; the help page says it goes straight to you [M]. The practical effect is that GMV Max reports a larger number than a paid-only report would, because it includes sales that would have happened without the ad [I].

Sources: F778, F779, F782, F784, F742

#### Where it is available and where you create it

Availability depends on the screen you use, and the lists differ slightly. As of December 2026:

| Where you create it | Markets the help page lists |
|---|---|
| TikTok Ads Manager (the main advertising tool) | Indonesia, Malaysia, the Philippines, Thailand, Vietnam, Singapore and the United States; the shop's operation country must be on the list [M] |
| Seller Center (the TikTok Shop seller's own control panel) | United States, United Kingdom, Indonesia, Malaysia, the Philippines, Thailand, Vietnam and Singapore [M] |
| Promote (the simplified promotion flow in the app) | Indonesia, Thailand, Vietnam, Malaysia, the Philippines and Singapore [M] |

In Ads Manager you open it by clicking GMV Max at the top of the dashboard [M]. In Promote you choose Get sales as the goal, then Maximize GMV, and either set an ROI target or accept the recommended ROI settings; for a custom promotion you set a target gross revenue (the total order value you aim for) [M].

Sources: F814, F820, F821, F824, F853–F856

#### Who can create a campaign: access and authorization

Four conditions must hold before the Create GMV Max ads button works in Ads Manager [M]:

1. A TikTok Shop is connected to your Business Center (the account-management hub that owns ad accounts, shops and TikTok accounts). If the shop has no Business Center connected, it does not appear in the shop list when you create a campaign.
2. You have Admin or Advertising Manager permission for the shop (when you run GMV Max for your own shop).
3. You have operator or admin access to the advertiser (ad) account.
4. That advertiser account is authorized to run GMV Max.

An agency that runs GMV Max for sellers needs ad promotion access to the shop it promotes [M]. If the button is greyed out, check items 3 and 4 first [M].

To authorize an ad account, you need admin access to the Business Center, the ad account must be owned by you, and you need permission to use it [M]. A partner ad account that is approved can create GMV Max campaigns and view ad performance for the shop in Ads Manager [M]. After an authorization is removed or a request is declined, you can send a new request at any time [M]. The authorization can be checked in Business Center [M].

Sources: F810–F818, F843–F847, F877–F880

#### The primary ad account

A shop has one primary ad account for GMV Max. If another ad account becomes the primary one, GMV Max access is revoked from the previous account and the shop's existing GMV Max campaigns there are paused [M]. In Seller Center the page says changing the GMV Max ad account turns off all existing GMV Max campaigns, and you must recreate them in the new account [M]. If the primary account has no active GMV Max campaigns, active ads in any ad account are not affected [M]. Once campaigns are on in the primary account, you can create more there at any time, under the same restrictions [M]. Common mistake: switching the primary account in the middle of a sale and losing all running campaigns at once [I].

Sources: F800–F803, F826

#### How GMV Max interacts with other shopping ads

A product can sit in only one of these systems at a time. The abbreviations are **VSA** (Video Shopping Ads, shopping ads built on a video) and **PSA** (Product Shopping Ads, ads that show products from a catalog).

| Situation | What happens |
|---|---|
| You create a Product GMV Max campaign for specific products that are already in a VSA, PSA or another GMV Max campaign | The Seller Center page says you must first remove them from those campaigns or close the campaigns [M] |
| A specific-product GMV Max campaign begins | VSA campaigns in the same ad account stop showing the selected products, and active PSA campaigns stop showing them too [M]. A VSA is paused if any of its products is in an active Product GMV Max campaign; in a multi-product PSA only the overlapping products stop [M] |
| A GMV Max campaign covers all products | All VSA and PSA ads in every ad account are turned off automatically [M] |
| You want one campaign for the whole product list | First close active VSA at ad group level and specific-product GMV Max campaigns across all ad accounts [M] |
| The GMV Max campaign ends | Paused shopping ads do not restart on their own; you restart them manually [M] |
| Store Promotion Ads run at the same time | Allowed; Store Promotion Ads and GMV Max can run together [M] |

History: existing LIVE, Product and Video Shopping Ad campaigns stayed active when the GMV Max change was introduced, and no action was needed before new GMV Max campaigns could be created (page dated 2025-07-01) [M].

Sources: F786, F804–F808, F819, F825, F827–F829

#### Attribution: which orders count

Attribution is the rule that decides which sales a campaign gets credit for. The help page for GMV Max gives these cases [M]:

| Case | Counted for GMV Max? |
|---|---|
| An order for a featured product while the campaign is active, even with no ad click or view | Yes |
| Product A bought within 1 day of an ad view or click, campaign active | Yes |
| Product A bought 3 days after an ad view or click | No |
| A different shop product bought after an ad click | No |

The page also says GMV Max calculates GMV for same-day orders with a one-day attribution window [M]. The first row and the third row look like they pull in opposite directions; the page does not say how they combine (see "What is not known") [I].

The shopping ads GMV Max replaces count differently: VSA and PSA track results at shop level with a 7-day click and 1-day view window, and count only paid performance, while Product GMV Max also counts organic GMV [M]. For that reason the page says not to compare their metrics directly [M].

Sources: F742–F746, F783, F838, F839, F841

#### ROI target, budget and delivery

Product GMV Max requires an ROI target in the Optimization goal section (the recommended one or your own) and a daily budget (the recommended one or your own) [M]. A campaign runs continuously once its scheduled start time is reached [M]. With an ROI target set, GMV Max spends automatically within the range of that target [M]. A lower ROI target tends to boost delivery and GMV, and a higher target may limit spend [M]; lowering the target can raise ad spend and total GMV [M].

Why it behaves this way: ROI is GMV divided by cost. A target of 4 means the system aims for about 4 units of GMV per 1 unit of ad cost. Accepting only impressions it expects to reach that ratio means a high target shrinks the set of impressions it will buy, and a low target widens it [I].

The platform gives two formulas for the recommended settings [M]:

- Recommended ROI = historical non-LIVE GMV divided by historical ad cost.
- Recommended budget = 2 times historical non-LIVE GMV divided by the ROI target.
- Non-LIVE GMV = total GMV minus LIVE GMV (LIVE means livestream selling, covered in 2.10).

Worked example, with invented figures for illustration [I]. A shop had total GMV of USD 15,000, of which USD 3,000 came from LIVE, and spent USD 2,000 on ads over the same period. Non-LIVE GMV = 15,000 - 3,000 = USD 12,000. Recommended ROI = 12,000 / 2,000 = 6. Recommended budget = 2 x 12,000 / 6 = USD 4,000, which is twice the historical ad spend. A second help page words the budget advice differently: set a budget of about 2 times historical non-LIVE GMV to leave room for growth [M]. That wording omits the division by the ROI target, so the two statements do not obviously match; the formula above is the one given for the recommended budget. The pages found do not state the length of the historical period.

GMV Max optimizes toward ROI daily, so frequent changes to the ROI target interrupt learning [M]. Keep the campaign budget at or above the total of the ad group budgets in related shopping ads to avoid unstable delivery [M].

Sources: F758, F795, F830–F832, F837, F921–F924, F973, F974

#### Product GMV Max settings and ROI (further rules)
ROI here equals Gross revenue divided by Cost [M]. Example [I]: 5,000 USD revenue on 1,000 USD cost is ROI 5.0.
- The campaign spends its full budget only if the ROI target is met; a high ROI target can lower budget utilization [M].
- Without past data, start with the system's recommended ROI and budget [M]. Keep each ROI setting at least three full days before adjusting [M]. Keep budget use below 80 percent and raise budgets when performance improves [M].
- One-click campaign creation [M]: an existing campaign's ROI cannot be higher than the baseline period; a new campaign's ROI must be below 5.0 for POP sellers and below 2.5 for L2L sellers.
- Commission savings waiver: one option is that the ROI target is at or below the recommended value with sufficient budget [M].
Sources: F1048, F1050, F1051, F1101–F1103, F1144, F1145, F1149

#### Creatives: videos, affiliate posts and generated images

GMV Max picks the creative (the video or image shown) itself. Items you control:

- **Video source.** To let GMV Max use videos made by affiliates (creators who promote a shop's products for a commission), set the video source to Affiliate post [M]. TikTok recommends authorizing those videos so GMV Max can use them [M].
- **Affiliate creative commission.** When a seller runs ads with an affiliate's video, the affiliate becomes eligible for affiliate creative commissions [M].
- **Labels.** The Active Ads label can appear only when the product has an active GMV Max campaign [M]. Affiliate videos featuring products in a GMV Max campaign receive a commercial content label [M]. In the EU and UK, organic content in a GMV Max campaign gets that label automatically [M].
- **Auto-generate images.** A toggle in the Ad creative module of a GMV Max campaign, limited to selected sellers using Product GMV Max in Ads Manager. It does not invent new products or replace the product's core visual identity [M].
- **Selection limit.** One help page says LIVE ad goals, GMV Max and Promote for others allow only one creative to be selected [M].

Sources: F740, F741, F753–F755, F780, F781, F785, F809, F850, F867

#### Affiliate cost optimization

Some advertisers using Product GMV Max in the US and Southeast Asia can use **affiliate cost optimization**, which takes affiliate cost into account along with ad cost [M]. To use it: create a new campaign, choose Product GMV Max as the type, choose GMV Max Pro under Setup Mode, and in the Target and budget section choose Ad + Affiliate ROI as the objective [M]. It may need historical affiliate promotion data and a mix of affiliate and in-house creatives [M]. Set a daily budget high enough that it does not limit delivery [M]. What "GMV Max Pro" includes beyond this is not described on the pages found.

Sources: F737–F739, F896, F897, F1009

#### GMV Max Coupon

GMV Max Coupon gives shoppers a discount that the system offers to people it judges need a nudge. Availability is still rolling out and limited to some advertisers running GMV Max [M]. You need the required shop and campaign permissions, including Net Sales Access for the relevant shop [M]. Turn it on with the GMV Max Coupon setting when creating or editing a campaign [M].

How it costs money [M]:

- The cost rate defaults to 3% and can be set from 1% to 50%. A recommended range may appear by product category.
- Every net sale in an active GMV Max campaign is charged at that fixed rate.
- Coupon cost is billed separately from ad spend and is reported with revenue from coupons as dedicated metrics.
- Merchants who enable it can get TikTok-funded subsidies of up to 60% of their own coupon cost.

Who sees a coupon: shoppers the system expects to buy at the listed price may not get one. Once claimed, a coupon is valid for a limited time (no duration given). Formats, values and placements differ by country or region [M].

Worked example [I]: a campaign has USD 10,000 of net sales and the default 3% cost rate. Coupon cost = 10,000 x 0.03 = USD 300, billed apart from ad spend. If the subsidy were the full 60%, TikTok would fund up to 0.60 x 300 = USD 180, leaving USD 120. The page says "up to", so 180 is a ceiling. Common mistake: setting the rate and forgetting that it applies to every net sale in the campaign, not only the coupon-using orders [I].

Sources: F759–F771

#### Commission waiver and one-click campaign creation

A **commission** here is the percentage fee the platform charges the seller on an order [I]. The commission-savings page describes a waiver option for orders attributed to an active GMV Max campaign on advertised products or LIVE, and a waiver option for first-time advertisers, meaning sellers who have never spent on GMV Max Ads [M]. The pages found give no rates or amounts.

One-click GMV Max campaign creation lets the system create campaigns for you before a promotional period [M]:

- It finds registered products that are not in active GMV Max campaigns and creates campaigns for them.
- It does not run if the shop is in shop-wide advertising mode or the products already have active ad campaigns.
- Agency GMV Max authorization must be completed 7 days before SS-level or 2 days before S-level promotions. After the approval period, campaigns are created automatically before the event starts.
- Auto-created campaigns can be paused, and their ROI target, budget, creatives and promotion days can be edited. Promotion Days are on by default.
- Registered products running in GMV Max qualify for major platform campaign benefits; extra Black Friday and Cyber Monday (BFCM) benefits require meeting all listed criteria (the criteria are not in the pages found). If benefits are missing, check that registered products are live in a GMV Max campaign with actual spend.

Meeting the requirements for support programs makes a campaign eligible but does not guarantee every benefit [M].

Sources: F756, F757, F772–F777, F871–F875

#### What the ROI counts, ROI protection and attribution (checked 2026-12-18)

**ROI and gross revenue.** The Product GMV Max reporting page (November 2026) defines gross revenue as the revenue of TikTok Shop orders, both paid and organic, attributed to the campaign, and ROI as gross revenue divided by cost [M]. The gross revenue page (August 2025) gives the Ads Manager formula as customer payment minus sales taxes plus platform price discount; the Seller Center formula for GMV is the customer payment [M]. The shop ads reporting page (August 2025) and the Maximize Net Sales page (November 2026) word gross revenue as less sales taxes and platform product discounts, so the discount treatment differs by page and is not settled [M] [I]. Whether refunds are counted is not stated on the reporting pages; Net Sales is revenue after refunds and belongs to the Maximize Net Sales goal [M].

**Attribution.** The attribution page gives no formal window for Product GMV Max, only examples: a purchase within 1 day of an ad view or click counts, one 3 days later does not, and nothing is said about the days between [M]. The Product GMV Max page says affiliate orders are attributed and uses a one-day window for same-day orders; the attribution page does not mention affiliate orders [M].

**ROI protection** is a daily programme: credit is total cost minus total gross revenue divided by (daily ROI target times 0.9) when the day's ROI is below 90% of the target and the campaign has more than 20 daily orders; the formula, TikTok's example and what voids a day are in [04](04-bidding-budget.md) section 2.7 and [03](03-campaign-structure.md) section 2.4 [M]. The recomputation is in [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md).

Sources: F1173, F1174, F1170, F1175, F1176, F1177, F778, F783, F1171, F1178, F1182, F1183

### 2.10 LIVE GMV Max and LIVE Shopping Ads

**LIVE** is TikTok's livestream feature; the virtual room where a stream plays and viewers buy is the liveroom [I]. Two ad products promote livestream selling: **LIVE Shopping Ads** (LSA), which add shopping options to LIVE videos to advertise livestreams [M], and **LIVE GMV Max**, the automated version. This section explains both, how they differ, and how they connect to the shop.

#### LIVE Shopping Ads compared with LIVE GMV Max

| Point | LIVE Shopping Ads | LIVE GMV Max |
|---|---|---|
| What it optimizes | The goal and attribution window are chosen in the ad group; delivery follows the schedule you set [M] | The whole liveroom from the chosen profile, paid and organic [M] |
| Pacing | The "maximum delivery" bidding strategy spreads budget evenly across the set schedule [M] | Delivers as fast as possible while the campaign can meet its ROI goals; it does not scale spend unless it can hit an ROI around the target [M] |
| What is counted | Orders inside the chosen attribution window [M] | All conversions in the liveroom while the campaign is active count toward gross revenue [M] |
| Number allowed | See the conflicts below | Only one LIVE GMV Max campaign per TikTok identity (the TikTok account the ads run as) [M] |
| Markets | Not stated on the pages found | Indonesia, Vietnam, Thailand, the Philippines, Malaysia and Singapore as of December 2026 [M] |

LIVE GMV Max has two creative types, Video-to-LIVE and LIVE-to-LIVE [M]; the pages found do not define them.

Sources: F904, F940–F945, F952, F958, F1000

#### Conflicts and pauses

- An active LIVE GMV Max campaign on the shop's primary ad account automatically pauses existing LIVE Shopping Ads on the shop's official TikTok account, whichever ad account created them. Those LSAs do not restart when the LIVE GMV Max campaign ends; you restart them manually [M].
- Before creating a new LIVE GMV Max campaign, existing LIVE Shopping Ads or LIVE GMV Max campaigns must be turned off [M].
- A single TikTok account cannot run LIVE GMV Max and standard LIVE Shopping Ads at the same time, or more than one LIVE GMV Max campaign [M].
- Disconnecting the official TikTok account from the shop, from Business Center, or from the linked ad account may pause LIVE GMV Max campaigns that use it [M].
- Disconnecting a TikTok account from Storefront (the shop's presence on TikTok) automatically pauses all active Video Shopping Ads and LIVE Shopping Ads that use it [M].
- Change after the GMV Max rollout: LIVE Shopping Ads can still be created by selecting a TikTok identity; the option to choose a TikTok Shop for an LSA campaign was removed, and official and marketing accounts can no longer be selected as the identity (dated 2025-07-01) [M].

Sources: F905–F907, F946–F951, F953, F960, F982, F983

#### Creating a LIVE GMV Max campaign

In Ads Manager (steps follow the help page's sections) [M]:

1. Have a TikTok Shop connected to your Business Center, and make sure the advertiser account has GMV Max authorization for the shop. If Create GMV Max ads is greyed out, you need operator or admin access and an authorized ad account.
2. Turn off existing LIVE Shopping Ads or LIVE GMV Max campaigns.
3. In the Optimization goal section, choose a LIVE ROI target: follow the recommended one or replace it.
4. In the Budget section, enter a daily budget. A recommended daily budget, based on LIVE performance over time, is shown and can be followed.
5. Publish. The campaign starts at the scheduled time, and budget settings can be changed at any time afterwards.

In Seller Center the same campaign is created in your primary ad account (switch accounts with the gear wheel next to the account name); the optimization goal is set to Gross revenue and you enter a LIVE ROI target in the Bid Strategy section. For edits to existing Full Shop LIVE GMV Max campaigns, several details such as promotion day, budget and ROI are on by default [M].

#### Attribution in LIVE GMV Max

All paid and organic conversions in the chosen LIVE event are attributed to LIVE GMV Max, and it counts orders from all shops during the event, including shops not used to set up the campaign [M]. Orders placed after a viewer leaves the LIVE event are not attributed to it [M].

Sources: F810, F811, F898–F900, F954–F965

#### Using a non-official TikTok account (exclusive authorization)

An official account is the TikTok account tied to the shop [I]. Creator or affiliate accounts are non-official. For these, LIVE GMV Max uses an **exclusive authorization**: the account's owner grants exactly one TikTok Ads account the right to run LIVE GMV Max on it [M]. The rules:

- A non-official account can give exclusive authorization to only one TikTok Ads account at a time. When requesting ad permissions with LIVE Video Permissions on, you must turn on Exclusive LIVE GMV Max permission [M].
- Switching exclusive authorization immediately pauses active LIVE GMV Max campaigns from the previous Business Center [M].
- If the owner has not given full ad permissions to the Business Center, an Edit Access option appears; clicking it grants them [M].
- Without exclusive authorization you can select the account only if no active LIVE GMV Max or LSA campaigns run on it [M].
- With exclusive authorization, conflicting LSA ad groups trigger a prompt to resolve the conflict during setup. At publish you can turn off all conflicting LSA ad groups with one click, after acknowledging the risks [M].
- Only conflicting LSA ads or other LIVE GMV Max campaigns are affected; Branding campaigns are not [M].
- The authorization becomes invalid if the non-official account later becomes an official account [M].
- To link the ad account, go to the GMV Max tab of the TikTok account's Asset detail in Business Center [M].

Sources: F869, F870, F981–F991

#### Creating LIVE Shopping Ads

1. Request access to one or more TikTok Shops in Business Center before creating the ads [M].
2. In the ad format section, choose Real-time LIVE for a livestream or Single video for an existing video [M]. With Real-time LIVE, no TikTok post is needed before the stream starts, and you select your TikTok Shop official account under Select an identity in Product source details [M].
3. Set the audience. The age selection must be 18+; the recommended audience size is Fairly Broad [M].
4. Set start and end date and time to match the LIVE session. The livestream must start within 48 hours of the planned start time [M].
5. Measure results in the Campaigns tab of Ads Manager or the ads dashboard in Seller Center [M].

#### Scheduling and time zones

LIVE Shopping Ads have three scheduling options [M]:

| Option | Fits | Budget |
|---|---|---|
| Set start time to run ad group continuously | Multiple LIVE sessions, no fixed end date | A total spending limit |
| Set start and end time to run ad group | One or several sessions with fixed start and end | Daily or lifetime budget |
| Set delivery duration to run ad group after LIVE starts | A single session; ends when it concludes | Not stated |

For a single session, choose a specific date and a two-hour timeframe [M]. LSA created in Ads Manager must have a scheduled start time, and start and end should match the broadcast [M]. Times are set in the ad account's UTC time, and that offset stays fixed all year with no daylight saving adjustment [M]. LSA time zones must be a full-hour or half-hour offset from GMT/UTC [M]. Since March 6, 2025, Ads Manager has an embedded Timezone Converter for scheduling LSA (dayparting is set in the selected time zone and converted to the Business Center account time zone) [M]. If the start and end times fall in different time zones, the end time may need a 1-hour adjustment forward or backward [M].

Worked example [I] using the help page's case: a stream starts at 2 PM in a UTC-6 place, and the ad account is on UTC-5 with no daylight saving. 2 PM at UTC-6 is 20:00 UTC, which is 3 PM at UTC-5, so the ad is scheduled for 3 PM [M, matches the page's stated answer].

Sources: F799, F910, F911, F926–F932, F934–F939

#### Attribution windows for LIVE Shopping Ads

An attribution window is how long after an ad contact a purchase can still be credited to the ad. LSA has three, chosen in the Bidding & optimization section [M]:

| Window | Counts |
|---|---|
| 7-day click | An order within 7 days of an ad click during the LIVE event; counts orders for the same shop or showcases, inside or outside the liveroom [M] |
| 1-day view | An order within 24 hours of an ad view during the LIVE event; same scope as above [M] |
| 30-minute click | An order within 30 minutes of an ad click during the LIVE event; only orders placed inside the liveroom [M] |

With several clicks or views, the order goes to the most recent one. Example from the page: under the current window, a product A purchase made in the shop after a LIVE click is attributed [M].

Sources: F747–F752, F901–F903

#### Optimization goals and audiences

- For ROAS (return on ad spend, revenue divided by ad cost [I]) start LSA with Gross Revenue Optimization [M]. The setup page says to set Optimization Goal to Gross Revenue in the Bidding & Optimization section [M]. For a LIVE Shopping event the launch page recommends Gross Revenue with a budget of a few hundred dollars to start [M].
- Use Viewer Retention only if Average Concurrent Users (ACU, the number of viewers in the room at one time) is a key priority or significantly poor. Upper-funnel goals such as Viewer Retention may complement lower-funnel LIVE campaigns [M].
- Call out promotions constantly in the stream, because new audiences keep arriving [M].
- If repeat buyers are unlikely to buy again, consider audiences of product-page viewers, add-to-cart and initiate-checkout users from the past 30 days, excluding buyers from the last 7 days [M].

Sources: F917–F920, F933, F1024, F1035

#### Viewer Boost and Creative Boost

Both are add-ons that spend an extra budget set apart from the main campaign, and neither reports sales results [M].

- **Viewer Boost** targets more viewers for the stream (its metrics are viewing metrics) [I]. You can create one per LIVE GMV Max campaign; it requires a TikTok Shop account with an active LIVE GMV Max campaign, and the campaign must have Target ROI mode on before you boost it. You set an additional budget and schedule. Reports show LIVE Views, 10-second LIVE Views, Cost per LIVE View and Average LIVE Duration, in both Campaign and LIVE reporting, but not GMV, orders or ROI [M].
- **Creative Boost** puts extra budget behind videos [I]. It supports only a daily budget, with a minimum of 10 USD or the equivalent in the account currency. It may be unavailable for videos with Ineligible status. It starts immediately after you confirm or at the start of your next LIVE event; with no end time it stays active each day for the set daily duration until the campaign ends. Data shows impressions, cost, CTR and video views, not GMV, orders or ROI. The ROI on the Creative Boost part of the budget is not guaranteed, and its spend is not counted in ROI compensation eligibility calculations [M].

Sources: F857–F866, F975–F979, F1018

#### Key LIVE accelerator program

An invite-only program, available to sellers who meet the eligibility requirements for the market and event [M]. To qualify for its benefits: upload at least 70 new non-AI-generated creatives in the seven days before each event day, enable Mega LIVE recommended mode for each event day (at least one day before), and keep the campaign budget large enough not to hit its limit during the event [M]. Arithmetic [I]: 70 creatives over 7 days is 10 new creatives per day. The Offer Center card for the program lists eligible campaigns, requirements and benefits; meeting requirements does not guarantee every benefit [M].

Sources: F875, F992–F996, F1023

#### How LIVE GMV Max counts its return (checked 2026-12-18)

LIVE ROI is total liveroom GMV divided by total ad spend, and LIVE GMV Max optimises liveroom traffic for the highest gross revenue of the event [M]. The page on differences from LIVE Shopping Ads gives the LIVE Shopping Ads ROI as ad gross revenue divided by ad cost, attributed at shop level with a 7-day click and 1-day view window, and the LIVE GMV Max ROI as total liveroom gross revenue divided by ad cost, attributed at liveroom level; the page states a scope rather than a day count: all conversions within the liveroom while the LIVE GMV Max campaign is active count [M]. LIVE GMV Max prioritises ROI and will not scale ad spend unless it can hit an ROI around the target [M]. Not stated on the pages read: a day-count attribution window (only the liveroom scope above), affiliate treatment, refunds, and a definition of gross revenue on the LIVE pages [M]. See [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md).

Sources: F1179, F1180, F1181, F898, F1177

### 2.11 Practitioner experience with GMV Max

Section 3 of this module collects what agencies and trade writers say about GMV Max. To read that material fairly you need the platform's own baseline: how it says to judge a campaign, where the numbers appear, and which settings it warns about. This sub-section gives that baseline; the practitioner findings follow in the evidence tables after the mechanics.

#### How the platform says to evaluate Product GMV Max

- Use ROI achievement (actual ROI against the target) as the key indicator [M].
- Evaluate in non-promotional periods, because seasonal events can heavily influence GMV [M].
- Do not compare Product GMV Max with VSA or PSA directly. They use different attribution: VSA and PSA count paid results at shop level (7-day click, 1-day view); GMV Max also counts organic GMV [M].
- ROI changes: GMV Max optimizes ROI daily, so frequent changes interrupt learning [M]. Lowering the ROI target can raise spend and total GMV [M].

Worked example of the ROI-target trade-off [I]: at an ROI target of 5, USD 1,000 of ad spend corresponds to about USD 5,000 of GMV. If you lower the target to 4 and the system therefore buys more, USD 1,500 of spend at ROI 4 would give about USD 6,000 of GMV: more total GMV, but at a thinner return per dollar. The help pages give the direction, not these numbers.

Sources: F795, F836–F841

#### Where the numbers are

- Product GMV Max performance can be viewed in Seller Center or the GMV Max tab of Ads Manager [M]. Some product-level metrics may not yet be available to every seller [M].
- Product ad click rate = total product clicks divided by total product views. For example, 300 clicks on 12,000 views is 300 / 12,000 = 2.5% [I, arithmetic on the page's formula; figures invented]. These product ad impressions, clicks and click rate exclude LIVE clicks and TikTok Ad Network data [M].
- Coupon cost and coupon revenue have dedicated metrics (see 2.9) [M].

Sources: F770, F848, F849, F851, F852

#### Settings on the shopping ads that GMV Max sits beside

Many sellers run VSA or PSA for products or periods GMV Max does not cover, so the official guidance for them matters when you compare results:

- Avoid similar ad groups with the same targeting, product or creative, because they compete with each other. Add a new creative about once a week or when fatigue appears [M].
- If cost per acquisition (CPA) is a concern, use the Cost Cap bidding strategy; the launch page says to raise the budget only after the ad has run for more than one day [M].
- For Clicks optimization you may set a custom cost cap per click; for Purchases optimization, a Target CPA to hold the average cost per order near a set level [M].
- For gross revenue optimization, enter a Target ROAS or leave it blank for the highest possible gross revenue [M].
- The Only show as ad checkbox on a Spark Ad (a boosted organic TikTok post) makes the video appear only as an ad, not organically [M].
- Keyword expansion for TikTok Shop ads: keywords can be typed or imported by CSV bulk upload; they must match the products in the ad group for a high relevance score; the guidance is to use broad match type; all keywords must be reviewed against TikTok Advertising Policies [M]. The pages found do not say whether this applies to GMV Max.

Sources: F796, F797, F833, F868, F916, F972, F1013–F1016, F1019, F1025

#### Paying for ads with GMV Pay

GMV Pay lets a seller pay for ads from sales proceeds. It is in limited testing and open only to invited sellers; sellers already on monthly invoicing cannot use it. It can be used alongside other supported payment methods [M]. To add balance or a payment method with GMV Pay, open Tools, then Settings, Billing and the Payment page in Ads Manager [M]. As of December 2026, no page found explains how it settles or what it costs.

Sources: F1028–F1031

### 2.12 Collaborative and platform-partner commerce

This section lists the routes other than Ads Manager by which products and shops reach TikTok, and what each route limits.

#### Catalog partners and platforms

Catalogs can be created in Ads Manager or with partners: BigCommerce, Ecwid, Shopify, Square, Loja Integrada, TRAY, VTEX, PrestaShop, WooCommerce and OpenCart [M]. Commerce assets such as creatives, catalogs and events are opened from Assets in the left-hand menu of Ads Manager [M].

- **Shopify.** The store must have TikTok set up before you manage catalogs. TikTok creates a separate catalog for each country the store supports, based on its market settings [M]. Auto-generated commerce catalogs are only for websites not built on Shopify [M].
- **Mobile measurement partner (MMP).** An MMP is an outside tool that measures app installs and purchases. For catalog match-rate troubleshooting, the View Content, Add to Cart and Complete Payment event types must be sent to the MMP platform [M].

Sources: F1036, F1039, F1040, F1041, F1042, F1043

#### Storefront links, catalog listing ads and where purchase happens

- TikTok Storefront product links do not need paid ad spend [M].
- Users see product details in the TikTok app, but the purchase is completed on the merchant's website [M].
- Opting in to TikTok catalog listing ads authorizes TikTok to display the advertiser's Product Content and brand identifiers on TikTok, including near third-party products [M].
- To disconnect a Storefront: Shopify sellers go to Settings, click TikTok account, then Disconnect, from the TikTok tab; non-Shopify sellers log in to TikTok Business Center and go to Shops [M]. Disconnecting automatically pauses the active Video Shopping and LIVE Shopping Ads that use the Storefront [M].

Sources: F876, F946, F1026, F1027, F1037, F1038

#### Sharing access with partners and agencies

- To share access with a partner or another Business Center: Ads tab, Account Management, Partner Management, then Add Partner. A former partner that no longer runs ads for your shop can unlink your shop from their Business Center [M].
- An agency running GMV Max needs ad promotion access to the shop, and must complete GMV Max authorization 7 days before SS-level or 2 days before S-level promotions to be covered by one-click creation [M]. An approved partner ad account can create GMV Max campaigns and view performance for the shop [M].
- A Spark Ad can pull a post from a TikTok account authorized through Business Center [M].

Sources: F818, F846, F872, F1044–F1046

## 3. Practitioner evidence

#### Where GMV Max meets catalog campaigns (2.1)
Practitioner articles in this part touch campaign overlap and a reported rule on return-on-investment targets; none is a controlled test. GMV (gross merchandise value, the total value of orders) Max is TikTok's automated shop campaign type, covered in a later section.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Pattern (practitioner article, 2 November 2026) [P] | States that ROI protection has applied since 25 February 2026, quoting the platform | Target ROI campaigns, TikTok Shop US | The ROI protection page (December 2026) describes the programme; the page states that protection covers campaigns created in Seller Center and Ads Manager starting 25 February 2026 [M], which agrees with the article |
| Influencer Marketing Hub (trade article) [P] | Says not to run a manual Product Shopping campaign and a GMV Max campaign on the same SKU, citing a TikTok warning of algorithm confusion and possible throttling | No test data shown | Only the main point (avoid overlap) is supported; the throttling effect is the author's report |

Sources: F172, F243, F1171, F1178

#### Creative timing and disclosure (2.2)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub (trade article) [P] | Cites TikTok research that over 63% of top-performing videos by click-through rate show their key message or product within the first three seconds | Sample and period not given | Only the headline figure is supported by the author's citation; no page used here confirms it |
| Pattern (practitioner article, 2 November 2026) [P] | Says organic content that promotes a product should carry a commercial content label via the content disclosure setting | Organic content promoting products, TikTok Shop US | Same as the platform's help page on disclosure (2.2) [M] |

Sources: F180, F244, F245

#### Combining GMV Max with older shop ads (section 2.6)
Practitioner coverage mostly repeats the platform's rule about what pauses when GMV Max starts.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Pattern (agency or vendor blog), 2 November 2026 | Publishing a Product GMV Max campaign for specific products turns off only those products' Video and Product Shopping Ads | Product GMV Max publish step, TikTok Shop US | Quotes the platform; the help pages say existing ads on the same products are paused or affected, and an all-products campaign pauses all Product Shopping Ads |

Sources: F514, F449, F456

#### Shop ads becoming GMV Max (sections 2.7 and 2.8)
A marketing trade publication reports the same shift the help pages describe.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub, article last updated 21 July 2026 | From July 2025 GMV Max became the default and only supported ad type for TikTok Shop; only the primary shop-linked ad account can launch GMV Max shop ads | Reported platform change dated July 2025 | Consistent with the migration and primary-account rules in the help pages |
| Pattern, 2 November 2026 | ROI of 5 means US$5 in sales for each US$1 of spend | TikTok Shop US; an opinion explaining the ratio | Matches the platform's ROI definition |

Sources: F589, F735, F736

#### GMV Max setup, learning, creative and ROI protection (2.9, 2.11)
Two trade articles repeat platform guidance and add their own rules of thumb. The platform quotes are largely consistent with the help pages; the author suggestions (creative counts, learning thresholds) carry no test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub article (undated) [P] | Suggests that a campaign short of 50 conversions in 7 days should broaden targeting, raise the bid or ROI ceiling, or add better creatives | Author opinion on the learning phase; no data shown | No official page found gives a 50-conversion rule |
| Same article [P] | Recommends 3-5 or more creatives per ad group so the system can test and rotate | Author recommendation; no data | Consistent with the platform's creative-rotation advice for shopping ads |
| Same article [P] | Cites TikTok benchmarks that GMV Max can improve cost per add-to-cart by up to 40% | Platform internal benchmark, not an author test | Not found on the help pages |
| Same article [P] | Cites TikTok's measurement tips: do not remove a video just because its early ROI is low | Platform tips as relayed | Partly matches the evaluation guidance |
| Same article [P] | Says performance volatility typically declines after about 25 results or 7 days of learning | Relayed for automated campaigns of this style | Partly matches: the help pages warn that frequent ROI changes interrupt learning |
| Same article [P] | With Highest Gross Revenue bidding, raise budget gradually, such as 30% per day, when 80% or more of the budget is regularly used | Highest Gross Revenue bidding | Partly supported; a help page states that with this bid strategy you should increase the budget by 30% once per day and watch the ROAS changes [M] ([source](https://ads.tiktok.com/resources/help/article/considerations-for-product-shopping-ads?lang=en)); no page found gives the 80% budget-use figure |
| Same article [P] | Describes ROI Protection: if ROI falls below 90% of target, TikTok may issue ad credits for part of the shortfall | Feature as described; no sample or period | The ROI protection page (December 2026) pays the gap to 90% of the target as ad credit, by a formula; "part of the shortfall" is the article's wording |
| Same article [P] | Hotana reported 54% more GMV, 62% lower cost per acquisition and a 10x ROI uplift against previous manual campaigns | Platform case study as reported; sample and period not given | No official page confirms it; case studies are selected results |
| Pattern blog post, 2 November 2026 [P] | ROI protection does not apply on a day you manually raise the ROI target or lower it more than once; nor on days you pause or delete the campaign, edit its products, switch to Max delivery or boost budgets | Product GMV Max, TikTok Shop US, quoting the platform | Matches the platform's warning about ROI changes |
| Same post [P] | ROI protection covers Target ROI campaigns, not Max delivery campaigns | Product GMV Max, US | The ROI protection page lists Max delivery products and liverooms as ineligible |
| Same post [P] | GMV Max aims for ROI daily, so ROI can fluctuate within a day | Product GMV Max, US | The official page says it optimizes ROI daily |
| Same post [P] | Target ROI is the default optimization mode: the seller sets the return and GMV Max spends toward it. Max delivery spends the full budget with no guarantee on return | Product GMV Max, US | Partly matches the official ROI-target pages |
| Same post [P] | For a new shop, run Max delivery with a set daily budget for 5-7 days, then switch to Target ROI if you want steadier ROI. For Video Shopping Ads, use a daily budget and run at least 7 days | New TikTok Shop, US; from the platform page About Max delivery optimization for GMV Max | Both scoped: the first applies to GMV Max in a new shop, the second to Video Shopping Ads |
| Same post [P] | Rule of thumb: keep an ROI target you can live with, avoid raising it, change it at most once a day, avoid editing products mid-campaign | Practical rule to keep ROI protection | Author opinion built on the platform's stated limits |
| Same post [P] | Reporting counts every order of an advertised product, including organic and affiliate; an all-products campaign turns off all VSA and PSA in every ad account; authorized affiliate videos are included when video source is Affiliate post; GMV Max Pro is still rolling out | Product GMV Max, US | Each matches the help pages |

Sources: F881–F886, F887–F894, F1004–F1006, F1008, F1032–F1034, F1171, F1172

#### LIVE GMV Max results and budget guidance (2.10)
Two advertiser cases and one budget guideline, all relayed by one article.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub article (undated) [P] | Sakura Baru (Indonesia) reported a 53.8% GMV uplift against a prior period and 9.6x ROI | LIVE GMV Max; sample and period not given | No official confirmation; selected case |
| Same article [P] | Cake Nong Pong Nok (Thailand) reported a 40% rise in live-event GMV and a 111% ROI achievement rate | LIVE GMV Max; sample and period not given | No official confirmation; selected case |
| Same article [P] | TikTok guidance suggests starting LIVE GMV Max with a budget 2-3 times higher than traditional live shopping ads | As relayed by the article | Consistent with the help pages' advice that the budget not limit delivery |
| Pattern blog post, 2 November 2026 [P] | While LIVE GMV Max is active on the shop's primary ad account, existing LIVE Shopping Ads on the official account are paused and do not restart on their own | LIVE GMV Max, US shop | Matches the help pages |

Sources: F1001–F1003, F1007

#### Practitioner GMV Max operating rules
Practitioner writing on changing GMV Max settings is opinion with no test data shown; it mostly adds cautious step sizes to the platform's three-day rule.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influencer Marketing Hub article | Raise budgets 20-30% per day once stable, not double | After campaign is stable | New; platform pages give 30% per day only for sale-day scaling in Video Shopping Ads |
| Same article | Change bids or ROI only after stability, e.g. 7 days or 50 conversions | Rule of thumb, no data | Partly consistent with the three-day minimum; stricter |
| Same article | Change ROI target or bid ceiling in 5-10% steps | Rule of thumb, no data | New; no platform step size found |
| Same article | Wait 2-3 full days or more after major edits before judging | After new creatives or ROI targets | Consistent with the three-day rule |
| Pattern (vendor), 2 November 2026 | ROI protection can apply on a day when ROI is below 90% of the daily target ROI | Product GMV Max, Target ROI, TikTok Shop US; quotes the platform | Matches the platform's wording per the vendor |
| Pattern (vendor), 2 November 2026 | ROI protection also needs more than 20 daily orders that day | Same conditions | Same |
| Pattern (vendor), 2 November 2026 | A campaign can hit its ROI target and still lose money; compute break-even ROI from your margins first | Opinion, TikTok Shop US | New. Example [I]: at 40% margin, break-even ROI is 1 / 0.40 = 2.5, so a target of 2.0 loses money |
Sources: F1163–F1169

## 4. Field hypotheses (untested)

#### Whether GMV Max can be avoided (video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "How To Use TikTok Ads - TikTok Ads Tutorial (Cut Ad Spend in Half)", summarized by an AI notebook tool | GMV Max is not optional for advertisers selling through TikTok Shop and works as a black box | Check in Ads Manager whether Sales-objective, TikTok Shop-destination campaigns can be created other than as GMV Max; compare reported results against any Showcase-based VSA run | Consistent with the migration page; "black box" is the video's characterization, not a platform term |

Sources: F590

#### Video claims about GMV Max (2.9)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "How To Use TikTok Ads - TikTok Ads Tutorial (Cut Ad Spend in Half)", summarized by an AI notebook tool [S] | GMV Max automatically runs targeting, bidding and creative and optimizes straight for revenue | Run a GMV Max campaign and a matched manual shopping ad on comparable products for the same days; compare ROI achievement, not paid-only ROAS | Partly consistent: the help pages describe an automated campaign driven by an ROI target and budget, and note it counts organic sales too, so "cut ad spend in half" is not stated by them |

Sources: F895

## 5. What is not known

- The full list of the 9 required and 27 optional product fields is not named in the pages used for 2.2; the Catalog Manager template is the reference.
- Feed size limits disagree: one platform page says fewer than 20 million products per file (and under 50GB), another says feeds of at most 50 million products each.
- Streaming genre limit: "Fields for Streaming Ads catalogs" (2 items, note allowing five) and "Creative Specs for Streaming Ads" (required, maximum 5) disagree as of August 2026.
- Singular Media Card timing: the page "About streaming ads" says both 2 seconds and 3 seconds.
- How much performance falls when the match rate drops below 90% is not published; neither is the product-count threshold at which Enhanced Catalog Review turns off.
- Whether schedule frequencies (hourly to monthly) apply to every catalog type is stated only on the streaming page used here.
- Platform pages state that flight priority accepts whole values 0 to 5 [M] ([source](https://ads.tiktok.com/resources/help/article/available-catalog-fields-for-travel-ads?lang=en)), that the airline name field accepts only listed names, starting with Delta Air Lines and American Airlines, with the full list continuing beyond what was shown [M] ([source](https://ads.tiktok.com/resources/help/article/available-catalog-fields-for-travel-ads?lang=en)), and that only the Genre and Custom label fields can fill Media Card labels [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-set-up-a-streaming-ads-campaign?lang=en)). The meaning of flight priority, the full airline list, cabin classes, the full loyalty program list and the SPU ID are not explained in the pages used.
- Which markets have Catalog Listing Ads, and what they look like, is not stated; the page says only "select markets" and that this may change.
- Which customers get Auto Template and auto-add images is not stated beyond "select".
- Which three postback events full Video Shopping Ads (Catalog) integration needs, and the fields inside the contents array: not in the material available.
- The five steps for Dynamic Showcase Ads and the full country lists for Product Shopping Ads and for the 15-country Shop Ads availability.
- Whether pages that still describe TikTok Shop as a Video Shopping Ads source have been updated: they conflict with the migration page; the migration page governs new campaigns.
- Rules or lookback windows for catalog retargeting audiences; split of impressions under "All products".
- Percentages and thresholds for Commission Savings; any detail on net-sales campaigns beyond approval of Net Sales Access.
- Why a product-level report can miss the ROAS metric.
- Whether the Ads Manager 50-product and Seller Center app 300-product limits for Specific products are intended to differ: both are stated by separate pages.
- How the "an order counts even without an ad click or view" rule fits with the example that a purchase 3 days after a view or click is not attributed; no page found explains it (2.9).
- A platform page states the recommended budget as 2 times historical non-LIVE GMV divided by the ROI target [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-product-gmv-max?lang=en)). The length of the historical period behind the recommended ROI and budget formulas is not known, nor why the other page gives the budget as "about 2 times historical non-LIVE GMV" without the division.
- Why the lists of GMV Max markets differ between Ads Manager, Seller Center and Promote (for example the United Kingdom appears only in the Seller Center list); no page found reconciles them (2.9).
- What GMV Max Pro includes beyond the affiliate cost optimization steps; the pages found do not define it (2.9).
- GMV Max Coupon: how long a claimed coupon stays valid, and the exact formats and values by country (2.9).
- Commission waiver for GMV Max: the rates or amounts, and the criteria for the extra Black Friday and Cyber Monday benefits (2.9).
- ROI protection: the threshold, credit formula and exclusions are stated on the ROI protection page (December 2026); what is not stated is how a campaign checks its 60-day history, (2.9). The start date, 25 February 2026, is on the ROI protection page [M]. (Sources: F1178)
- What Video-to-LIVE and LIVE-to-LIVE creative types are, and whether LIVE Shopping Ads are limited to particular markets (2.10).
- Market availability for GMV Pay, and its cost and settlement terms (2.11).
- Whether the keyword expansion guidance applies to GMV Max campaigns (2.11).
- The parameter name for catalog events: one help page says content_ids, another says content_id; no page resolves this.
- The Streaming catalog genre limit (maximum 2 versus up to five) is unresolved on the same page.
- The pages used here do not expand the labels POP and L2L for GMV Max sellers or say why their ROI caps differ.
- The pages do not state the exact error behavior per field when a value falls outside an accepted list.
- Whether the practitioner step sizes (5-10% ROI changes, 7 days or 50 conversions) improve results is not tested in any source.

## 6. Check yourself

1. Why do the help pages advise keeping all items in one catalog rather than several?
   **Answer:** Connecting several catalogs to one pixel or app can lower each catalog's match rate, because an event for an item in another catalog counts as unmatched. One catalog avoids the split. [M] [I]

2. A shop sends the product ID "shirt_red_m" in its events, but the catalog holds "SHIRT-RED-M". What happens and what is the right fix?
   **Answer:** The two are different strings, so every event for that shirt is unmatched. The fix is to make the site send exactly the catalog's value (or change the catalog), not to add a second catalog. [I]

3. A shop built all its events with Event Builder and the match rate will not rise. Why?
   **Answer:** Only events from Custom Code, the Events API or partner integrations send parameters. Event Builder events send none back, so no content ID arrives to match. [M]

4. Your site sent 2,000 Purchase events with content IDs in a week and 1,860 of those IDs exist in the catalog. What is the match rate, and what does the gap mean?
   **Answer:** 1,860 / 2,000 = 93%. The 140 unmatched purchases cannot be connected to any item, so they cannot help TikTok learn which products to show. [I]

5. A seller wants to start a Sales campaign with TikTok Shop as the destination and make a Video Shopping Ad. What can they do?
   **Answer:** They cannot create one that way any more. To create Sales-objective ads with a TikTok Shop as destination they create a GMV Max campaign; Video Shopping Ads can still be created with Showcase as the destination. [M]

6. What happens to existing shopping ads when you start a Product GMV Max campaign, and what happens when it ends?
   **Answer:** For specific products, Video Shopping Ads using those products are paused and Product Shopping Ads stop showing them; a campaign covering all products turns off all VSA and PSA in every ad account. Paused ads do not restart on their own; you restart them manually. [M]

7. Why should you not compare Product GMV Max results directly with Video or Product Shopping Ads results?
   **Answer:** They count differently. Video and Product Shopping Ads track paid results at shop level with a 7-day click and 1-day view window, while Product GMV Max also counts organic GMV, so its number is larger. [M]

8. GMV Max Create button is greyed out. What should you check first?
   **Answer:** Operator or admin access to the ad account, and that the ad account is authorized to run GMV Max for the shop. [M]

9. What does changing an ROI target do, and why should you not change it often?
   **Answer:** A lower ROI target tends to boost delivery and GMV, and a higher target may limit spend. GMV Max optimizes toward ROI daily, so frequent changes interrupt learning. [M]

10. A LIVE GMV Max campaign becomes active on a shop's primary ad account while the shop has LIVE Shopping Ads on its official account. What happens?
    **Answer:** The existing LIVE Shopping Ads on the official account are paused automatically, whichever ad account created them, and they do not restart when LIVE GMV Max ends; you restart them manually. [M]

## 7. Connects to

- [02 — Signals](02-signals.md): the pixel, events and product IDs that the catalog is matched against.
- [03 — Campaign structure](03-campaign-structure.md): the Sales objective, Manual versus Smart+ campaigns, and where GMV Max fits among campaign types.
- [04 — Bidding and budget](04-bidding-budget.md): ROI targets, cost caps, learning time and budget scaling that carry over to shop ads and GMV Max.
- [05 — Audiences](05-audiences.md): Shop Activity audiences, retargeting and the 18+ and broad-audience advice for shop ads.
- [06 — Creative](06-creative.md): Spark Ads, catalog videos and affiliate videos used as shop creative.
- [11 — Diagnostics](11-diagnostics.md): match-rate checks and unmatched-event exports as a starting point when results fall short.

## 8. Changelog

What changed in this module after its first check, newest first. The same rows, with those of the other modules, are in [15 — Sources and changelog](15-sources-changelog.md), section 7.

### 2026-12-18: ROI protection and gross revenue corrected, return figures and LIVE ROI added (T-09)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 07, section 2.8 (Gross Revenue (Shop)) | Gross revenue is the payment after sales taxes and platform product discounts are removed | Two wordings, unreconciled: formula page and Product GMV Max reporting page add platform discounts back; shop ads reporting page and Net Sales page word it as removed (corrected twice on 2026-12-18; see 2.8); Seller Center GMV is the customer payment | F1170 | (Sources: F1182, F1183)
| 07, section 3 evidence tables and section 5 | "No help page describes ROI protection"; "no help page states its threshold, credit size or eligibility" | The ROI protection page (December 2026) states threshold, formula, eligibility and voiding edits | F1171, F1178 |
| 07, section 2.9, new sub-section at the end | ROI defined as GMV divided by cost "by the platform's own recommended-ROI formula" only | Reporting-page definitions of gross revenue and ROI (discount wording differs by page); attribution examples (1 day counts, 3 days does not); refunds and affiliate-on-the-attribution-page not stated | F1173, F1174, F1176, F1177 |
| 07, section 2.10, new sub-section at the end | LIVE ROI not defined | LIVE ROI is total liveroom GMV divided by ad spend; differs from LIVE Shopping Ads ROI in numerator and attribution level | F1179, F1180 |

### 2026-12-17: catch-all sub-sections moved to their topics (T-15)

No sentence, number or tag changed; only headings did, where shown. No section number changed, and the link `15-sources-changelog.md` uses into this module (`#5-what-is-not-known`) still works.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 07: Extending 2.2: general product fields and event parameters | 2.13 Supplementary field rules, limits and account details | Section 2.2, after "Common mistakes"; heading now "General product fields and event parameters: exact rules" | none: moved, text unchanged |
| 07: Extending 2.2: GTIN | 2.13 Supplementary field rules, limits and account details | Section 2.2, after "General product fields and event parameters: exact rules"; heading now "GTIN" | none: moved, text unchanged |
| 07: Extending 2.2 and 2.4: event parameters and the content_id spelling | 2.13 Supplementary field rules, limits and account details | Section 2.4, after "Common mistakes"; heading now "Event parameters and the content_id spelling" | none: moved, text unchanged |
| 07: Extending 2.4: purchase counting in reports | 2.13 Supplementary field rules, limits and account details | Section 2.4, after "Event parameters and the content_id spelling"; heading now "Purchase counting in reports" | none: moved, text unchanged |
| 07: Extending 2.5: Travel catalogs (flights, hotels, destinations) | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Common mistakes"; heading now "Travel catalogs: field rules (flights, hotels, destinations)" | none: moved, text unchanged |
| 07: Extending 2.5: Automotive catalogs | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Travel catalogs: field rules (flights, hotels, destinations)"; heading now "Automotive catalogs: field rules" | none: moved, text unchanged |
| 07: Extending 2.5: Streaming catalogs and Media Cards | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Automotive catalogs: field rules"; heading now "Streaming catalogs: field rules and Media Cards" | none: moved, text unchanged |
| 07: Extending 2.7: Video Shopping Ads add-ons, Spark Ads and budgeting | 2.13 Supplementary field rules, limits and account details | Section 2.7, after "Common mistakes [I]"; heading now "Video Shopping Ads: add-ons, Spark Ads and budgeting (further rules)" | none: moved, text unchanged |
| 07: Extending 2.8: accounts, linking and Business Pages | 2.13 Supplementary field rules, limits and account details | Section 2.8, after "Legacy: TikTok Storefront"; heading now "Accounts, linking and Business Pages (further rules)" | none: moved, text unchanged |
| 07: Extending 2.9: Product GMV Max settings and ROI | 2.13 Supplementary field rules, limits and account details | Section 2.9, after "ROI target, budget and delivery"; heading now "Product GMV Max settings and ROI (further rules)" | none: moved, text unchanged |
