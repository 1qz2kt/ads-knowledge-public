# 07 — Catalog and commerce ads: product data, matching, product sets, Shops

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.1 to 2.4, 2.6 to 2.13, 3.1, 3.3, 3.5, 4.1, 4.2, 5, 6 and 7; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module covers the lower-funnel campaigns that sell a list of products rather than a single ad. It sits after [06-creative](06-creative.md) because a catalog ad is a creative that Meta assembles per person from your product data, and it feeds the diagnostics and playbook modules that need to know where product-data problems show up.
**Read first:** [01-system-model](01-system-model.md) (the auction and the learning phase), [02-signals](02-signals.md) (the Pixel, the Conversions API, event IDs), [03-campaign-structure](03-campaign-structure.md) (objectives, Advantage+ campaigns), [05-audiences](05-audiences.md) (custom audiences, Advantage+ audience), [06-creative](06-creative.md) (formats and enhancements), [10-measurement](10-measurement.md) (attribution, incrementality).
**After this you can:**
- Build a product feed that Meta accepts, choose between a scheduled feed, a partner-platform sync and the Batch API, and say what "replace" and "update" do to your products.
- Read a catalog match rate, explain why a product event fails to match an item, and fix the three usual causes.
- Design product sets and say what Meta's "include other products" option does to them.
- Explain how prospecting and retargeting differ in a catalog campaign, what Meta recommends for audiences and exclusions, and what is and is not known about which is better.
- Describe what changed for Shops when checkout moved to the seller's website in September 2025, and how collaborative ads and promotions work.

## 1. The idea in plain words

A shop with 3,000 products cannot write 3,000 ads, and it would be a waste if it did: most visitors care about three or four of them. A catalog campaign solves that by separating the products from the ad. The business gives Meta a list of everything it sells, with a name, a price, a picture, a web address and a stock status for each item. The business also keeps the tracking code on its website that reports what each visitor looked at, put in a basket or bought.

When someone opens Facebook or Instagram, Meta picks the items from the list that this particular person is most likely to want, and builds the ad on the spot: a row of product cards, one image, or a small storefront. Someone who looked at a red jacket yesterday may see that jacket and two like it. A stranger may see the best sellers. The business writes the ad frame once; the content changes for every viewer.

For this to work three things have to line up. The list has to be accurate and current: a wrong price or an item that is out of stock either breaks the ad or sends a person to a dead end. The tracking events have to use the same product codes as the list, because otherwise Meta sees "someone viewed item 8841" and has no way to know which row of the list that means. And the business has to decide which products to put in play, and to whom to show them: people who already showed interest, or new people who have not.

Most of the failures beginners meet are failures of the first two. Ads that do not deliver, products that are rejected, a match score stuck at zero: nearly always the cause is a feed field in the wrong format, or a product code that differs by one character between the website and the list.

Around this core sit a few related pieces. Meta also runs a storefront inside its apps. Until 2025 people could pay there; now they are sent to the seller's own site to pay. Brands that sell through other retailers can borrow the retailer's list and tracking to advertise (collaborative ads). Sellers can attach discounts to the products. And hotels, airlines, car dealers and estate agents use the same machinery with their own item types.

### Key terms used in this module

Each term is given in plain words first, then precisely.

- [**Catalog**](14-glossary.md#catalog) (British "catalogue" in some Meta pages). In plain words, it is the list of products Meta shows ads from. Precisely, it is the container, held in Meta's tool Commerce Manager, of the items that ads and Shops draw from; Meta chooses which items to show each person using events sent by the Pixel or the app software development kit (SDK) `[M]`. The catalog type (Products, Travel, Automotive and others) is chosen at creation and cannot be changed afterwards `[M]`.
- [**Commerce Manager**](14-glossary.md#commerce-manager). In plain words, it is Meta's screen for managing catalogs and shops. Precisely, it is the Meta tool where catalogs, data sources, product sets, diagnostics and shop settings live `[M]`.
- [**Item**, **SKU** and **item ID**](14-glossary.md#item-id). In plain words, an item is one sellable product; its ID is the code that identifies it. Precisely, each row of a product catalog is one product, meaning one unique size or colour variant, and the `id` field is a unique code, preferably the stock-keeping unit (**SKU**, the seller's own code for one exact product); it is case-sensitive, at most 100 characters, used once, and must differ from any group ID `[M]`.
- [**Product feed**](14-glossary.md#product-feed). In plain words, it is the file or link that carries your product list to Meta. Precisely, it is a data file or URL (CSV, TSV, XML or Google Sheets) from which Commerce Manager reads items, either once or on a schedule `[M]`. A catalog can also be filled by a partner-platform sync, the Batch API or Meta's website crawler.
- [**Data source**](14-glossary.md#data-source). In plain words, it is one of the ways products get into a catalog. Precisely, it is a feed, partner sync, manual entry, Pixel or API feeding the catalog; each product shows which source added it and which source last updated each field `[M]`.
- [**Item group** and **product variant**](14-glossary.md#product-variant). In plain words, a variant is one version of a product (a size or colour); the group is the product they all belong to. Precisely, variants share an identical `item_group_id` (often the parent SKU) but each has its own `id` and differs by at least one variant attribute such as colour or size `[M]`.
- [**GTIN**](14-glossary.md#gtin). In plain words, it is the barcode number. Precisely, a Global Trade Item Number, given as digits only (UPC 12 digits, EAN 13, JAN 8 or 13, ISBN-13 or ITF-14); an `mpn` (manufacturer part number) is the alternative `[M]`.
- [**Replace** and **update**](14-glossary.md#replace-and-update) uploads. In plain words, replace means "this file is the whole truth"; update means "change only what is in this file". Precisely, a replace upload adds new products, updates existing ones and deletes products missing from the file; an update upload only adds and updates and ignores what is missing `[M]`.
- [**Batch API**](14-glossary.md#batch-api). In plain words, it is a way for software to send item changes straight to Meta without waiting for a scheduled file fetch. Precisely, the Catalog Items Batch API (`items_batch`) takes create, update and delete requests for many items in one call `[M]`.
- [**Content ID**](14-glossary.md#content-id). In plain words, it is the product code a website event reports. Precisely, it is the value in the `content_ids` (or `contents`) parameter of a Pixel event; it must exactly match a catalog `id` (or an `item_group_id` when `content_type` is `product_group`) `[M]`.
- [**Catalog match rate**](14-glossary.md#match-rate). In plain words, it is the share of your product events that Meta can tie to a product in the list. Precisely, it is the share of product events (ViewContent, AddToCart, Purchase) whose content IDs match an item in the catalog, over the last 28 days with up to 48 hours' delay `[M]`. It is a different thing from Event Match Quality, which scores customer-data matching ([02-signals](02-signals.md)).
- [**Product set**](14-glossary.md#product-set). In plain words, it is a named subset of the catalog, such as "shoes under 100". Precisely, a group of catalog products used to choose which products an ad promotes and which collections appear in a Shop `[M]`. Every catalog has an uneditable default set, "All products".
- [**Advantage+ catalog ad**](14-glossary.md#dynamic-ad) (also called a dynamic ad or catalog ad). In plain words, it is an ad whose products Meta picks per person from your catalog. Precisely, one product with three names: "dynamic ads" (old), "Advantage+ catalog ads" (developer pages and most practitioners), and "ads showing product media" (the current Help Centre wording) `[M]`. This module uses "Advantage+ catalog ads".
- [**Retargeting**](14-glossary.md#retargeting). In plain words, it means showing ads to people who already looked at your products. Precisely, a catalog audience built from people who viewed or added products without buying, within a retention window `[M]`.
- [**Prospecting**](14-glossary.md#prospecting). In plain words, it means showing ads to people who have not been to your site. Precisely, a broad audience of people who have not visited or purchased, where Meta uses its models to pick products it predicts they will respond to `[M]`.
- [**Shop**](14-glossary.md#shop). In plain words, it is a storefront inside Facebook and Instagram. Precisely, a Meta-hosted storefront where catalog products are tagged in posts and browsed; since September 2025 a purchase from a Shop is completed on the seller's website `[M]`.
- [**Collaborative ad**](14-glossary.md#collaborative-ads). In plain words, it is a brand advertising products on a retailer's site, using the retailer's catalog and tracking. Precisely, the retailer shares a catalog segment (part of its catalog) with the brand, which runs Advantage+ catalog ads against it `[M]`.
- [**Promotion** and **offer**](14-glossary.md#promotion). In plain words, a discount attached to products or an ad. Precisely, a promotion is an active discount shown on an eligible ad (possibly with the promo code auto-applied); an offer is one created in Commerce Manager, Ads Manager or an offer feed `[M]`.
- [**Country feed**](14-glossary.md#country-feed): an extra feed that overrides certain main-feed fields, such as price, title and description, for viewers in one country `[M]`.
- [**Language feed**](14-glossary.md#language-feed): an extra feed that overrides certain main-feed fields for viewers who use one language `[M]`.
- [**Quantity to sell**](14-glossary.md#quantity-to-sell): the number of units of a product that Meta may sell for you, held in the `quantity_to_sell_on_facebook` field, which replaces the older `inventory` field `[M]`.
- [**Offers integration**](14-glossary.md#offers-integration): the way a platform partner sends sellers' discounts to Meta so they show on Meta's shopping surfaces and flow correctly through orders `[M]`.
- [**Review feed**](14-glossary.md#review-feed): a file in which a platform or seller sends customer product reviews to Meta so they can show on the shop `[M]`.
- [**Value optimisation for profit**](14-glossary.md#value-optimisation-for-profit): telling Meta how much profit each product makes, through a margin per product in the catalog feed, so that delivery aims at profit rather than revenue `[M]`.

## 2. Mechanics

### 2.1 What a catalog is, and why catalog ads exist

**What it is.** A catalog is the list of products (or other items) from which ads and Shops are built. Meta lists what catalog data feeds: ads showing product media, the "Show products" option next to other ad creative, product tags on Instagram, AI shopping in Meta's assistants, Shops and Shops ads, direct checkout, and collaborative ads `[M]`. Meta says the catalog can be used across all Advantage+ sales campaigns `[M]`.

**Why the system works this way.** A conversion-optimised campaign asks Meta to find people likely to take an action. In a shop with many products the action is only likely for a specific product. Splitting the problem in two lets each part do what it is good at `[I]`: the catalog carries stable facts about each product (name, price, image, link, stock), and the Pixel or app SDK carries the person's behaviour. Meta then ranks which catalog items suit which person, using events from the Pixel, the SDK or on-platform activity `[M]`. The ad is assembled at delivery, so price and stock changes in the catalog reach the ad without a new ad being written `[M]`.

**The three parts.** Meta's developer documentation describes three parts: a catalog feed (images, descriptions, prices); the Pixel or app events, which measure actions and build audiences; and ads generated from the catalog that show items matching the audience `[M]`. The first two must be joined, which is what the Pixel or SDK connection and the match rate in 2.4 are about. A Pixel or app SDK connected to the catalog is required for Advantage+ catalog ads and for match-rate reporting `[M]`. A Meta page lists what ads showing product media need: the catalogue in Commerce Manager, the Meta pixel installed on the website with required events, the Meta SDK if there is a mobile app, and the pixel or SDK connected to the catalogue `[M]` ([source](https://help.instagram.com/321000045119159)).

**Catalog types.** Chosen at creation, not changeable: Products; Travel (hotels and rentals, flights, destinations); Automotive (vehicles for sale, vehicle financing offers); Streaming media; Apps and software; Publications; Professional services; Activities; Property; Local products and services; Other `[M]`. The catalog API calls the non-commerce kinds "verticals" (media titles, apps and software, articles and publications, services, activities) and each restricts which item types it accepts: a hotel item cannot be added to a commerce catalog `[M]`. Whether these two lists describe the same thing is not stated; the API vertical parameter and the Commerce Manager types are probably different scopes `[I]`.

**One catalog or several.** Meta recommends one catalog holding all products, for consistency and accuracy across ads `[M]`. Separate catalogs are for different catalog types (for example products versus travel). One Meta page says "one catalog per product or service type", which agrees with this reading `[M]`. The mechanism is in 2.4: several catalogs sharing one Pixel can each show a lower match rate `[M]`.

**Where you see it.** Commerce Manager (Get started, or Assets, then Catalogs). Creating a catalog needs a business portfolio in which you have full control `[M]`.

**Decision it drives.** Whether to use catalog ads at all depends on whether you have more than a few products and a working Pixel; which catalog type to create depends on what you sell. Choose the type deliberately because it cannot be changed `[M]`.

**Common mistakes.** Creating a second catalog for convenience (it splits events and review); creating the wrong type; assuming the catalog fills itself from the website (the Pixel source works only for product catalogs and needs microdata tags on product pages, see 2.2).

**Catalog verticals in the programming interface.** The types you see in Commerce Manager (Products, Travel, Automotive and so on) are listed above; it is not stated whether these match the "verticals" of the interface. Meta's command-line tool for ads gives one list of vertical values: `adoptable_pets`, `commerce` (the default), `destinations`, `flights`, `generic`, `home_listings`, `hotels`, `local_service_businesses`, `offer_items`, `offline_commerce`, `transactable_items` and `vehicles` `[M]`. A second developer page says the `vertical` field is required when you create a catalog through the API `[M]`. The two pages disagree on whether the field can be left out and fall back to `commerce`; no page found says which is current, so set the field explicitly `[I]`. The list is longer than the Commerce Manager list (it includes pets, offer items and transactable items), so the two lists are still not shown to be the same thing.

A catalog must have at least one product category for its items `[M]`. Developer feeds can also be created with new feed type values: `MEDIA_TITLE`, `APP_AND_SOFTWARE`, `ARTICLE_AND_PUBLICATION`, `SERVICE` and `ACTIVITY`; the page introduces the list with "such as", so it is partial `[M]`. The Batch API accepts the same values as `item_type` `[M]`.

**Consequences of "one catalog".** Meta's catalog page adds these reasons and limits `[M]`:
- Everything in one catalog can be viewed and managed in one place, and all products are then available to sell in the Shop. Product sets group products for a season or celebration, so you do not need a second catalog for that.
- Keeping events for your products in one catalog stops event data being split, which Meta says helps build your audience; this is the same reason the match rate is not split.
- Ads from a brand-new catalog can take several weeks to reach full performance, so Meta recommends not creating a new catalog and running ads from one already used for ads.
- Only one catalog can be connected to your commerce account when you set up Shops, and the connected catalog cannot be switched later.
- If you already hold several catalogs with different products and no overlap, you can upload their feeds into one main catalog. Catalogs managed on Shopify can sync localised data and translations for certain markets into Commerce Manager.

Why the commerce-account rule matters `[I]`: the "cannot be switched" rule turns a convenience decision into a permanent one. If you set up Shops against a throwaway catalog, you lose either the Shop's link or the catalog's event history.

**Commerce account, Commerce Merchant Settings and test shops.** A **commerce account** is the record that connects a Facebook Page, optional Instagram account and one catalog into a Shop. The business must own the Page, the catalog and the optional Instagram account before you create the commerce account in Commerce Manager `[M]`. A commerce account connects only to a catalog the same business owns `[M]`. Removing the catalog from the business deletes the commerce account `[M]`.

The **Commerce Merchant Settings (CMS) account** is created after the merchant-onboarding steps are complete; developers use it to fetch the Page ID, catalog ID and similar details `[M]`. A developer using Commerce Manager redirects receives the CMS ID in the redirect parameters; a seller finds it by logging into Commerce Manager and selecting the commerce account `[M]`. Partners that add commerce to a seller who already has an ads catalog should upgrade that catalog rather than create a new one, to avoid discrepancies, and must add any missing mandatory commerce fields `[M]`.

To try the flow without real data, create a test shop in Commerce Manager with Create a Test Shop; test accounts need no bank, routing, tax, payment or real catalog details to place test orders, and test orders appear in Commerce Manager where you can list, mark as shipped, refund and cancel them `[M]`.

**Access you need for catalog work in the API.**

- The `catalog_management` permission lets an app create, read, update and delete business-owned catalogs where the user is an admin `[M]`. Reading the Product Set Media Titles edge and the Product Catalog Apps and Software edge also requires it `[M]`, and so does the catalog integration used by commerce partners `[M]`.
- To use the Catalog API or Batch API you need the right Marketing API access level and must have accepted the catalog terms of service, which happens when you create your first catalog in Business Manager `[M]`.
- Video-template tools in Meta's ads server for AI-assistant connectors need access to the Product Video Creator and to Commerce Manager `[M]`.

Sources: F1–F10; F11; F12–F14; T07-B official#S1, F4, F15; F673, F674, F677, F681–F687, F689, F690, F703–F705, F707–F712, F714, F715, F728–F733, F766, F770, F847, F969

### 2.2 Creating a catalog and a product feed

#### 2.2.1 Ways to fill a catalog

Meta lists seven ways to populate a catalog, with different effort and coverage `[M]`:

| Method | What it is | Suits | Set-up effort |
|---|---|---|---|
| Manual | Type products into Commerce Manager | Small, stable inventory; all types except travel, car and local | Low |
| Data feed | A file or URL read on a schedule | All types | Medium |
| Partner platform | A sync from Shopify, WooCommerce, BigCommerce and others | Online products | Medium |
| Social media | Meta AI finds products in Page or Instagram posts or ads | Online products | Low |
| Website | Meta crawls the site (currently eligible businesses only) | Online products | Low |
| Meta Pixel | Microdata tags on product pages update the catalog | Online products (not travel or automotive) | High |
| Batch API | Developer sends item changes | All types, large and fast-changing inventory | High |

Partner platforms named by Meta: adMixt, BigCommerce, CedCommerce, DataCaciques, Ecwid, Feedonomics, GoDataFeed, Magento, OpenCart, Productsup, Quipt, Rithum, Shift4Shop, Shopify, Squarespace, Wix and WooCommerce `[M]`. Products synced from a partner appear under Data sources; edit them on the partner platform, because manual changes in Commerce Manager are overwritten at the next sync `[M]`. For Shopify the Facebook and Instagram app syncs products and sets up the Pixel and Conversions API; it needs a Shopify online store that is not password protected, the Basic plan or higher, a Facebook Page, and a Meta business portfolio that owns the Page `[M]`.

The Pixel as a source has prerequisites: PageView firing on each product page, microdata tags on the page (OpenGraph, Schema.org or JSON-LD), catalog and Pixel in the same business portfolio with full control of both, and the Pixel having fired in the last seven days. Once running it updates products within about 15 minutes of an interaction, and products removed from the website are deleted from the catalog after seven days `[M]`. If a scheduled feed and the Pixel both update the same catalog they can overwrite each other; to use both, limit the Pixel to certain attributes in the Pixel settings section "Inventory information updates" `[M]`. Disconnecting a Pixel deletes all products that Pixel added `[M]`.

#### 2.2.2 Feed formats and size

Formats: CSV, TSV, XML (RSS or Atom) and Google Sheets are in the developer reference; the Help Centre also lists XLSX `[M]`. Check the live specification before building a feed. A Google Sheet must hold the data on its first tab, be shared as "anyone with the link", and be made with a personal Google account rather than a Workspace account `[M]`. CSV written by code must quote fields that contain commas or spaces and double any quote inside a quoted field; spreadsheet exports need no extra quoting `[M]`. An XML feed must start with an XML declaration `[M]`.

Size: a one-off upload up to 100 MB; a scheduled feed up to 4 GB (compress anything over 1 GB); about one million items per feed is the recommended ceiling, so split larger catalogs; a single line or row may not exceed 5 MB `[M]`. A feed URL must start with http, https, ftp or sftp and point to the file itself; password-protected feeds take credentials in the feed settings `[M]`.

Header names must match the specification exactly, in US English, and the example rows of any template must be replaced `[M]`. Meta's field labels "Recommended" and "Additional" do not decide acceptance; leave a field out rather than invent a value `[M]`.

#### 2.2.3 The fields

Meta's Help Centre lists these as required for every product: `id`, `title`, `description`, `availability`, `condition`, `price`, `link`, `image_link`, and `brand` `[M]`. For Advantage+ catalog ads the developer page adds that at least one of `gtin`, `mpn` or `brand` must be present; if none applies, set `identifier_exists` to `no` or `false`; if neither a GTIN nor an MPN is supplied, Meta reports a missing-identifier error and the item is not eligible `[M]`.

| Field | Rule |
|---|---|
| `id` | Unique, SKU preferred, case-sensitive, up to 100 characters, different from any `item_group_id`. For catalog ads it must exactly match the content ID in the Pixel code `[M]` |
| `title` | Up to 200 characters; Meta recommends under 65 to avoid cut-off. No promotional words ("Sale", "Free delivery"), no subjective phrases ("Bestseller"), numerals not words, no all-caps `[M]` |
| `description` | Plain text, 30 to 9,999 characters, no links, no all-caps, different from and longer than the title, only product information `[M]` |
| `rich_text_description` | Optional HTML subset (p, b, i, ul, li); shown in Shops, not supported in ads; a plain `description` is still required as fallback. Limit: 9,999 bytes after sanitising, counting markup and entities (bytes, not characters; a later check of Meta's pages still lists the units as not known, see section 5); HTML that cannot be parsed is rejected `[M]` |
| `availability` | Developer reference: `in stock`, `out of stock` or `preorder` (preorder only for integrations eligible for preorders); the Help Centre lists `in stock` and `out of stock` `[M]` |
| `condition` | Developer reference: `new`, `refurbished`, `used`, `used_like_new`, `used_good`, `used_fair`, `cpo` and `open_box_new`; the Help Centre lists `new`, `refurbished` and `used` `[M]` |
| `price` | Number, space, three-letter ISO 4217 currency code, full stop as decimal separator, no symbol (for example `9.99 USD`). One currency per data file `[M]` |
| `sale_price` | Must be below `price` or it is not shown. `sale_price_effective_date` takes two ISO 8601 timestamps; without it the sale price stays until removed `[M]` |
| `link` | Starts with http:// or https://; must return HTTP 200; for Shops the domain must belong to the business and not be a Facebook domain `[M]` |
| `image_link` | JPEG or PNG, at least 500 × 500 px (600 × 600 px for Advantage+ catalog ads, see 2.6), under 8 MB. To replace an image you must change its URL, otherwise the change is not noticed `[M]` |
| `additional_image_link` | Extra images. The developer field reference allows up to 50 additional image URLs per item, separated by commas or spaces; a commerce-platform best-practice page says up to 10 and the articles and publications reference up to 20, so the pages are not reconciled `[M]` |
| `brand` | Up to 100 characters `[M]` |
| `item_group_id` | Shared by variants; up to 100 characters, case-sensitive, not equal to any `id` `[M]` |
| `gtin` / `mpn` | GTIN digits only, no dashes; give it only if certain. `mpn` up to 100 characters `[M]` |
| `google_product_category`, `fb_product_category` | Name or ID; most specific category; `google_product_category` at least 2 levels deep and `fb_product_category` at least 3 levels deep when a third level exists (see 2.2.5); if none is supplied Meta assigns one from other fields; a supplied Facebook category overrides it `[M]` |
| `size`, `color`, `material`, `pattern`, `gender`, `age_group` | Variant and attribute fields; `size` is required for Shops and for categories such as clothing and shoes `[M]` |
| `status` | `active` (default) or `archived`; only active items show in ads or Shops. The older name `visibility` still works `[M]` |
| `shipping` | `Country:Region:Service:Price`, for example `US:NY:Ground:9.99 USD`; powers the "free delivery" overlay when the price is `0.0` and the rule covers a whole country `[M]` |
| `quantity_to_sell_on_facebook` | Shops only; whole number; 999,999 for in stock with no tracked quantity; required for checkout-related use `[M]` |
| `internal_label` | Up to 5,000 labels per product, 110 characters each, visible only to you, used to build sets `[M]` |
| `custom_label_0` to `4` | Text up to 100 characters each; `custom_number_0` to `4` whole numbers `[M]` |
| `video[0].url` to `video[19].url` | Up to 20 direct-download video links, up to 200 MB each `[M]` |

Meta's pages still disagree on some limits (the number of extra images; the range of `custom_number`, see 2.2.5). Where pages differ, this module gives the developer reference's value where it settles the question, notes the other figures, and advises checking the live specification before building. Meta also states that items on Shops India need `manufacturer_info` where it applies, and that `product_disclosures` (up to 20 per product) are required for products that need them `[M]`.

**Variants.** Variants share an identical `item_group_id`; each has its own unique `id` and differs by at least one variant attribute; a different main image alone does not make a distinct variant. Every variant in a group fills the same variant fields (size, colour and so on), including out-of-stock ones. A manually created product can have up to 100 variants; a data feed up to 800 for one product, with a Commerce Manager warning above 300 `[M]`. Worked example: a T-shirt sold in 3 sizes and 4 colours is 12 rows, each with a unique `id` (for example `tee-S-red`) and the same `item_group_id` (`tee-shirt`) `[M]`. Keep the product's original `id` on one variant and all variants in the same feed, because the old `id` carries the event history; replacing a feed without variants by a variant feed deletes the old ID and can harm Advantage+ catalog ads because ranking must be rebuilt `[M]`.

#### 2.2.4 Scheduling, replace versus update

A feed can be uploaded once or fetched on a schedule. Commerce Manager schedules are hourly, daily or weekly; the API also accepts monthly `[M]`. A scheduled fetch cannot run more often than once an hour; for faster changes Meta points developers to the Batch API (one developer page names a Direct Upload API for the same purpose; read the `items_batch` reference before relying on either) `[M]`. A scheduled feed that fails several times may pause; resume it from Settings, Schedules `[M]`.

Why two upload types exist `[I]`: a catalog changes in two ways, rarely (products come and go) and constantly (price, stock). Re-reading the whole file for a price change is slow, and deleting products only by omission needs the whole file. So Meta offers both.

- **Replace** (the default for scheduled uploads): the file is the whole truth. New products are added, existing ones updated, and products not in the file are deleted. It is slower `[M]`.
- **Update**: faster; adds and updates only; products or fields missing from the file are ignored. To delete one product, add a `delete` field set to true and upload once; to clear a field, leave it empty (or 0 for `sale_price`) and upload once `[M]`.

Meta gives two cadence recommendations. One page says Meta recommends a daily replace plus more frequent update schedules ([source](https://www.facebook.com/business/help/397103717129942)); other Meta advice also allows an hourly update schedule combined with a weekly or monthly replace schedule to remove outdated products ([source](https://www.facebook.com/business/help/2284463181837648)). Replace and update schedules on the same feed must be at least 10 minutes apart; schedule the upload after your own feed refresh (feed updated at 09:00, upload at 09:15) `[M]`.

Worked example `[I]`: a shop's feed is rebuilt at 02:00. It sets an hourly update schedule (price and stock changes reach Meta within the hour) and a weekly replace schedule (a product dropped from the feed on Tuesday is deleted by Sunday). If the shop used only an update schedule, a product removed from the file would stay in the catalog indefinitely.

**Other rules.** A given product `id` can exist in only one product feed at a time. A supplementary feed can only update items that already exist, never add or remove them. Do not mix item-level API writes with feed-managed items, because Meta does not track API-created items in the feed `[M]`. When several data sources update the same field, Commerce Manager's data source priorities decide (the lowest number wins); a skipped field returns the warning `property_blocked_by_source_prioritization_processor` `[M]`. Product data rules (Data sources, Settings, Add rule) can change capitalisation, find and replace, set a default value or apply a regular expression to future uploads `[M]`.

**Out-of-stock items.** Meta recommends marking items out of stock rather than deleting them, so that people can still be retargeted with similar available items; out-of-stock products are not shown in ads and stay in Shops for up to 56 days marked "sold out"; archived items are not shown anywhere `[M]`. For discontinued products one developer page advises setting `visibility` to staging; this is probably stale since `status` replaced `visibility` `[I]`.

**Batch API.** `POST /{catalog_id}/items_batch` carries creates, updates and deletes for many items in one request (requires `item_type`); `localized_items_batch` handles localisation; status is read with `check_batch_request_status` using the returned handle. Payloads are limited to 30 MB and 5,000 items per request (30 MB set on 8 October 2025) `[M]`. The older `POST /{catalog_id}/batch` is deprecated and unavailable from Marketing API v27 (released 4 November 2026) `[M]`. Meta's developer page says batch is mostly used for stock, and that fast-selling items should keep volatile fields (stock) in the batch and the rest in a scheduled feed, with no field in both `[M]`. No rate limit for the Feed, Batch or Diagnostics APIs was found.

**Localisation.** A catalog can be localised with country and language override feeds: price, sale price, status and availability may be given only in a country feed, never in a language feed (a change dated 2 October 2024, announced for API v22.0). Viewer precedence: language-and-country values, then language values, then country values `[M]`. An item may carry localised fields for at most 350 language-and-country pairs, and a catalog over 100,000 items must use one feed per language or country `[M]`.

**Where you see it.** Commerce Manager, Catalog tab, Data sources (feeds, schedules, "Request update now", upload summary); Products tab (each product's "Added by" source).

**Decision it drives.** Which source owns which field (images from the partner platform, prices from the data feed), how often to run update uploads, and whether to rely on replace to remove products.

**Common mistakes.** Uploading an XML or CSV file that has the wrong number of columns (a feed-level error); using the same image URL after changing the picture; leaving example rows in a template; a replace upload with a partial file (it deletes everything not in the file); updating prices by hand in Commerce Manager when a partner sync owns the field (the next sync overwrites it).

#### 2.2.5 More field rules, categories, country and language feeds, and update rules

**Required fields: where the pages differ.** The Help Centre lists nine fields as required for every product (above). The developer pages draw the line differently `[M]`:
- Shops requires `title`, `link`, `image_link`, `price`, `availability` and `condition`, plus category fields such as `size` for clothing and shoes.
- For a strong product experience Meta lists `id`, `title`, `description`, `availability`, `condition`, `price`, `link`, `image_link` and `brand`.
- Identifiers: one developer page says either `gtin` or `mpn`, plus `brand`, should be visible for each product; the Advantage+ catalog page says at least one of `gtin`, `mpn` or `brand` is enough (see 2.6). Treat the stricter reading as the safe one.
- If `identifier_exists` is omitted, Meta treats the product as having an identifier `[M]`. Set it to `no` or `false` for products without one: leaving it out means Meta then expects a GTIN or MPN.

What to do differently: build the feed to the nine-field list, because it satisfies every page. Two further rules: add `rich_text_description` when a description is longer than 200 characters; and a blank or omitted `wa_compliance_category` neither stores nor clears that category `[M]`. The page found does not say how to clear a stored value, so a blank cell cannot be used for that.

Provide only values you can substantiate; leave a field out rather than invent one `[M]`. Preorder availability should be used only when your integration supports preorders, because setting `availability` alone does not switch on preorder processing `[M]`.

**Two feed schemas for the status value.** The catalog `status` field accepts `active` or `archived` (module). The commerce-partner feed schema documents a different column, `product.productStatus` (CSV) or `productStatus` (JSON schema), that accepts only `active` or `inactive` `[M]`. These are two documented schemas for different integrations; do not copy a value from one into the other. To hide a product from one channel only, list that channel in `disabled_capabilities` (see 2.3) `[M]`.

**Product categories.**

**What it is.** A category tells Meta what kind of thing a product is. Two category fields exist: `google_product_category` (GPC, Google's public list) and `fb_product_category` (FPC, Meta's own list). Meta uses the category for three jobs: category-specific field requirements, ad performance, and, in the United States only, tax.

**Category depth.** The developer pages give minimums: `google_product_category` must be at least 2 levels deep, and `fb_product_category` at least 3 levels deep when a third level exists `[M]`. `google_product_category` must come from Meta's latest downloadable list of supported categories `[M]`. Adding a GPC to every product is recommended because it may improve ad performance `[M]`.

**What each category does `[M]`.**
- A GPC can be used to decide whether items require a size (US only).
- An FPC can override the tax category Meta assigns automatically (US only). Add the `fb_product_category` field to the feed file; providing your own overrides Meta's automatic assignment.
- Sellers who use category-specific fields must also provide a GPC or an FPC. The recommended category-specific fields are all optional, and extra attributes can be used per category.
- For now you may give a GPC, an FPC or both. If both are given, category-specific fields are read from the GPC, with fallback to the FPC.

**Tax inference order `[M]`.** Meta takes the first value present in this order: `commerce_tax_category`, a valid `fb_product_category`, a valid `google_product_category`, then your default tax setting. A valid FPC therefore beats a GPC for tax, even though the GPC wins for category-specific fields. Worked example `[I]`: a product carries GPC 404 (Televisions) and no other category field; its tax category is inferred from that GPC. If you add an FPC that maps to another tax category, that one is used instead.

**Mapping examples.** Meta publishes a mapping from GPC IDs to Facebook categories. Some IDs map to more than one row `[M]`:

| Google product category | Facebook category |
|---|---|
| 267 Mobile Phones | Electronics > Cell Phones & Smart Watches > Cell Phones |
| 264 Mobile Phone Accessories | Cell Phone & Smart Watch Accessories |
| 278 Computers | Computers & Tablets (second row: Desktop Computers) |
| 404 Televisions | TVs & Monitors > TVs |
| 1294 Video Game Consoles | Video Game Consoles & Video Games > Video Game Consoles |
| 1279 Video Game Software | Video Game Consoles & Video Games > Video Games |
| 554 Baby & Toddler Furniture | Baby Products > Nursery > Nursery Furniture |
| 491 Health Care | Health & Beauty > Health |
| 604 Household Appliances | Home > Large Appliances (second row: Small Kitchen Appliances) |

Because one GPC ID can have two rows, the mapping cannot be applied blindly: check which row Meta assigns to your product before relying on a tax or category outcome `[I]`. The catalog subvertical `baby_feeding` corresponds to the GPC Baby & Toddler > Nursing & Feeding > Baby & Toddler Food `[M]`.

**Country feeds and language feeds.**

**What they are.** A **main feed** holds each product's default data. A [**country feed**](14-glossary.md#country-feed) is an extra feed that overrides certain main-feed fields, such as price, title and description, for viewers in one country. A [**language feed**](14-glossary.md#language-feed) does the same for viewers who use one language, according to one Meta page; the localisation rule in 2.2.4 says price, sale price, status and availability may be given only in a country feed, so Meta's pages differ on what a language feed can override. A data feed may contain only one currency, so other currencies need a country or language feed `[M]`. After a base catalog exists, you can upload these feeds with alternate product data `[M]`. Separate per-country or per-language catalogs can be merged by importing their country and language information or by uploading country and language feeds `[M]`.

**Why it works this way.** Every product in the catalog is one row in the main feed. Localised data cannot be a second product row, because that would split the product's event history `[I]`. So an override feed holds only the fields that differ and is attached to the main row by the content ID: each product needs the same content ID in the main feed and in its country or language feed, and matching IDs pair each product with its localised data `[M]`.

**Who sees what `[M]`.**
- Items in the main feed show everywhere unless a country-specific override exists for that item.
- The viewer's phone or app language chooses the language data; the viewer's location chooses the country data.
- Worked example from Meta: default country US, USD prices in the main feed, GBP prices in a UK override feed. UK viewers see GBP; viewers in countries with no override see the main-feed USD prices.
- If you upload a country feed or set a default country, Instagram Shopping tags show only in countries where the catalog has prices (an easy rule to miss: a product with no price in a country has no tag there).
- Mixed currencies in the main feed, instead of localised prices, can lead Meta to show only products in the most common currency.

**Pages that differ (both true under different conditions).** One Help Centre page says that for Shops, when only some products have localised data for a country, only those products are shown there; if the catalog has no localised data for a country, main-feed data is shown. Another page says that for ads and Instagram product tags, products without localised data still show with their default main-feed data `[M]`. The condition is the surface: Shops hides products without data for the country; ads and tags fall back to the main feed. Check which surface you depend on before deciding to localise only part of a catalog.

**The `type` filter.** In the API, the `type` filter chooses the override type: `language`, `country` or `language_and_country` `[M]`.

**Changing and removing localised data `[M]`.**
1. To change values, edit and reupload the country or language feed. If you update the main feed but not the country or language feed, the most recent country or language data is still delivered.
2. To hide a product completely in one country, set its `status` in that country's feed to `archived`. For a temporary gap, set its `availability` to `out of stock` in that country's feed. The `availability` field is not available for every product or service type.
3. If a product is deleted from the main feed, its localised data is kept for up to 90 days. If the product returns within 90 days it reattaches automatically; if it will not return, delete it from the country or language feed too.
4. Before deleting localised data, choose the Update or Replace upload setting; to see which a scheduled feed uses, check Next update under Data sources. To remove all localised data in a feed, delete the whole feed: open its settings, scroll to Delete data feed, click Delete, then Delete again to confirm.

Worked example `[I]`: a product is removed from the main feed on 1 March. Its UK price row is kept until about 30 May (90 days). If the product returns on 15 May, the UK price row reattaches without a new upload; if it returns on 5 June, it must be uploaded again.

Product data versions, a related feature, are limited-access: contact your sales representative to request access `[M]`.

**Editing price, sale price and availability.** Meta's help page on updating availability and prices adds `[M]`:
- The fields you update in the data file are `availability`, `price`, `sale_price`, `sale_price_effective_date` and `status`. `availability` is required (`in stock` or `out of stock`); `price` is required and is a number, a space and a three-letter ISO 4217 currency code, with a full stop as decimal point and no currency symbol.
- A sale price must be lower than the full price or it will not be shown. Meta recommends also setting `sale_price_effective_date` so you control when the sale price applies; without it the sale price stays active until you remove it.
- **Removing a sale price with the Update setting:** set `sale_price` to 0 or empty and upload the file. Do not simply delete the whole `sale_price` column, because an update upload ignores fields that are missing from the file (see 2.2.4) and the old sale price would stay `[M]`.
- Remove the sale price after a sale ends to avoid confusion in Commerce Manager. With a scheduled feed, saving the updated file on the hosting site updates the catalog at the next scheduled upload time; otherwise upload the file in Commerce Manager `[M]`.

**Feed uploads and API rules.**

**Choosing a route.** Meta describes three ways to set a feed up: a step-by-step guide, Commerce Manager or the Marketing API `[M]`. The Catalog API supports both scheduled feed uploads and one-time direct uploads `[M]`. Feed API uploads can be ad hoc or hourly, daily or weekly; official guidance is that hourly is an option, not a requirement `[M]`. For item-by-item changes through the Product Item node, update one item at a time only when volume is very low; high volume should use the Feed API or the Batch API `[M]`. Use the Batch API when you need to create or update product information more often than once an hour; otherwise use the Feed API `[M]`.

**Feed and product IDs.** A product ID can exist in only one product feed at a time, and a catalog can hold one or more feeds `[M]`. Store the product feed ID: it lets you check upload status and errors or change the schedule `[M]`. After an upload, take `feed_id` from the response, then query its upload sessions and errors to see whether it failed `[M]`. To add a schedule, pass the `schedule` parameter in a POST to the catalog's `product_feeds` edge `[M]`. With the Graph API use the Facebook product ID as the identifier `[M]`.

**Replace and update feeds.** A Replace Schedule refreshes the whole feed, and items missing from the file are deleted `[M]`. Schedule replace uploads outside working hours to avoid product-update lag `[M]`. Replace uploads for the same product must not overlap in time `[M]`. Update uploads cannot delete products but can create new ones `[M]` (an update "adds and updates"; creation is allowed, while a supplementary feed can only update existing items).

**Variants and `previous_id`.** When you add variants to an existing product, set `previous_id` to link each variant to the original product `[M]`. Without it, replacing a feed that has no variants with one that has variants removes the original item IDs from the catalog `[M]`; the same consequence applies to Advantage+ catalog ads (2.2.3).

**Batch API rules.** Fields updated through the Batch API must not also be in your feed, for consistency reasons `[M]`; for fast-selling products the scheduled feed should omit volatile fields such as inventory `[M]`. Batch updates are sent in the POST payload with no feed file or URL `[M]`. Because order inside a batch is not guaranteed, combine all updates for one product into one update `[M]`. Avoid creating new products through the Batch API; create them through the primary replace feed `[M]`. Chunking feeds and batch calls does not raise rate limits `[M]`. The older `/{catalog_id}/batch` endpoint, used only for product items, is unavailable in Marketing API v27 and later; migrate to `/items_batch` before upgrading `[M]`. The statement above that no rate limit was found still stands.

**Partner platforms.** For partner integrations, Meta states the sync frequencies: non-volatile catalog fields need a full catalog sync at least every 24 hours and a delta sync (changes only) every hour `[M]`. Any item missing from a primary replace feed upload is deleted `[M]`. Commerce-partner integrations that use the generic feed files API need a partner integration with Meta and its `commerce_partner_integration_id` `[M]`. The `file` parameter is required and takes the uploaded file or a URL `[M]`. If `applies_to_all_products` is `true`, Meta ignores `applicable_products` and shows the profile for all products; in a shipping zone, `applies_to_entire_country` can replace a list of states `[M]`. The merchant settings API can set `merchant_status` to `externally_disabled` and reports a seller as set up when `shop_setup` equals `SETUP` `[M]`.

**Deep links.** Deep link data in your feed overrides deep link information Facebook collects from App Links metadata with its crawler `[M]`.

**CSV details.** In a CSV feed the first row must hold the field names in the same order as the values in every later row `[M]`. Meta points to CSV and TSV sample files on the catalog reference page `[M]`.

**Product-set enumerations for non-commerce catalogs.** For Media Titles product sets, `media_category` accepts only Movie, Music, TV Show or Other. For Apps and Software, `app_category` accepts Games, Productivity, Social, Entertainment, Education, Utilities, Lifestyle, Health & Fitness, Business or Other. `publication_category` accepts Article, Ebook, Audiobook, Blogpost, Book, Magazine, Newspaper, Report, Whitepaper, Journal, Newsletter or Other `[M]`. A product set with no filters contains every item in the catalog `[M]`.

**Catalog management tools.** In Meta's command-line and assistant-connector tools: a dataset must be connected to an ad account and/or a catalog before use; a catalog cannot be deleted while it has active feeds or ads referencing it; deleting a product feed also removes its products, except products that another data source also supplies; deleting a feed rule removes only the transformation rule, leaving the feed and products unchanged `[M]`. Product gallery and video inputs replace the full ordered selection, and the main image can only be added or replaced, not removed `[M]`. Video template modes include `add_library_asset`, `add_uploaded_asset` (PNG, JPEG or MP4 files), `apply_meta_template`, `preview` and `save` `[M]`.

**Quantity to sell and inventory.**

**What it is.** **Quantity to sell** is the stock count you give Meta for a product, held in the `quantity_to_sell_on_facebook` field (see the field table in 2.2.3). It exists for Shops, where Meta needs to know how many units a buyer can order. Meta lists these ways to update inventory: the Commerce Manager screen, a scheduled or manual feed upload, the Feed API and the Batch API `[M]`. The Commerce Manager screen is suited to a small product set, testing and similar uses `[M]`. The catalog Batch API gives near real-time updates of fields and is mostly used for stock `[M]`.

**Why a threshold helps.** Stock levels in your warehouse and in the catalog are updated at different times, so a delay can let a shopper order the last unit twice (overselling). When a product is close to running out you can set its catalog quantity to zero as a cautious threshold `[M]`. Meta also recommends restocking regularly because out-of-stock products hurt user experience and brand perception `[M]`.

Worked example `[I]`: a feed refreshes hourly and a product sells about 6 units an hour in a busy hour. With 5 units left in the warehouse and a catalog that still says 5, up to 6 orders can arrive before the next refresh. Setting the catalog quantity to 0 when the warehouse shows 5 or fewer stops that, at the cost of selling the last units only on other channels.

For seller-initiated order cancellations, set `restock_items` in the cancellations API to restock the product `[M]`.

**Limits stated by the developer field reference.** The developer field reference gives these `[M]`:
- **Additional images:** up to 50 additional image URLs per item according to the developer field reference, separated by commas or spaces (two other Meta pages say 10 and 20; see the field table above and section 5). The main image must be a JPEG or PNG of at least 500 x 500 pixels and under 8 MB.
- **`rich_text_description`:** the limit is 9,999 bytes after sanitising, counting markup and entities (so it is bytes, not characters, according to the developer field reference; a later check of Meta's pages still lists the units as not known, section 5). HTML that cannot be parsed, has no body or is too large after sanitising is rejected with an error. The sanitiser removes `aside`, `img`, `hr`, `meta`, `script` and `style` elements and warns you.
- **`availability`:** `in stock`, `out of stock` or `preorder` (preorder only for integrations eligible for preorders).
- **`condition`:** `new`, `refurbished`, `used`, `used_like_new`, `used_good`, `used_fair`, `cpo` and `open_box_new`.

What to do differently: when pages disagree on any of these, use the developer reference values above, and still check the live specification before a large build, because the limits are volatile (as of December 2026).

One more conflict is not resolved. One developer page says `custom_number` fields accept whole numbers from 0 to 4,294,967,295; the field reference says whole numbers from -4,294,967,296 to 4,294,967,296. Both agree that fractions such as 5.5 are rejected `[M]`. The platform's pages disagree on whether negatives are allowed, so keep values at zero or above, which satisfies both.

**Value formats in the field reference.** Each rule below is a validation rule: a value that breaks it can be rejected or can lower item quality `[M]`.

| Field | Rule |
|---|---|
| Content ID (`id`) | Unique, ideally the SKU, and appears only once in the catalog |
| `description` | Plain text, not all capitals, no links; no HTML tags or character entities (HTML belongs in `rich_text_description`) |
| `price`, `sale_price` | Number, a space, then a three-letter ISO 4217 currency code, such as 9.99 USD; period as decimal point, never a comma. A `sale_price` is required for every item on sale |
| `link` | Starts with `http://` or `https://`, valid, answers HTTP 200 OK, and is not a Facebook domain or Page |
| `video[0].url` to `video[19].url` | Up to 20 videos per item; each file up to 200 MB; must be a direct download link, not a player page such as YouTube; `video[0]` is the default video; 4:5 preferred when possible |
| `gtin` | Digits only, no dashes or spaces, and only if you are sure it is right. UPC is 12 digits (North America); EAN 13 (Europe); JAN 8 or 13 (Japan); ISBN-13 for books; ITF-14, 14 digits, for multipacks |
| `mpn` | If an item has no GTIN, give the manufacturer part number: it helps Meta classify the item |
| `item_group_id` | All variants of one product share it; case sensitive; should differ from every content ID to avoid collisions |
| `size` | A space between words and numbers, such as US 12 or 15 months |
| `color` | Words, not a hex code |
| `age_group` | `adult`, `all ages`, `teen`, `kids`, `toddler`, `infant` or `newborn` |
| `gender` | `female`, `male` or `unisex` |
| Extra variant attributes | Up to 3 per item; core variant attributes (size, color, gender, pattern) cannot be reused as extra ones |
| `sale_price_effective_date` | Start as YYYY-MM-DD, then T, then a 24-hour time 00:00 to 23:59, then a UTC offset from -12:00 to +14:00; after a slash repeat the same format for the end. If omitted, an item with a sale price stays on sale until you remove the sale price |
| `user_rating`, `rating_count` | Rating 0.0 to 5.0 (one decimal). A count of zero is allowed only when the rating is also zero; if either is above zero, the other must be above zero |
| `unit_price` | Amount, currency and unit sent together (never a part-filled object); currency must equal the item's price currency |
| `expiration_date` | ISO 8601, YYYY-MM-DD |
| `status` | `active` or `archived`; active by default if blank. Archived items are not shown in ads or the shop |
| `shipping_weight` | Unit `lb`, `oz`, `g` or `kg` |
| `internal_label` | Single quotes around each value, commas between labels, up to 5,000 labels of 110 characters; stored in lower case, so write them in lower case. Product sets match a label as a whole value, so a "contains" condition on labels is unreliable |

Worked example `[I]`: a sale from 1 December 2026, 09:00 to 31 December 2026, 23:59 in Central European Time is written `2026-12-01T09:00+01:00/2026-12-31T23:59+01:00`. The offset +01:00 lies inside the allowed -12:00 to +14:00 range. A user rating of 4.5 with a rating count of 0 would break the paired rule above and be flagged.

XML feeds: attributes from Google's Merchant Center specification should carry the `g:` prefix, but Meta also accepts them without it. Attributes not in Google's specification, such as `video`, can be added without a prefix, and the `video` element and its `url` child must be unprefixed `[M]`. The character limits in the attribute tables apply to product catalogs.

**Capability switches and market-specific fields.**

- **`disabled_capabilities`:** hides an item from selected channels. Four capabilities can currently be disabled: `mini_shops`, `marketplace_shops`, `ig_product_tagging` and `da`. Leaving the field out of an update may keep the old disabled state, so omission does not reliably switch a capability back on `[M]`. To re-enable, send the field explicitly.
- **`native_commerce`:** a blank or unrecognised value does not clear existing eligibility; set it to `No` to mark a product ineligible `[M]`.
- **WhatsApp:** `wa_compliance_category` is treated as `DEFAULT` when no category is set `[M]`.
- **Shops India data check:** when the check applies, `manufacturer_info` is required. If `origin_country` is not `IN`, both `importer_name` and `importer_address` must be filled; `importer_address` needs `street1` (a string) and `country` (a two-letter ISO code). A failed check can still limit the item's visibility in Shops for people in India `[M]`.

Mistake to avoid: assuming a blank cell reverses an earlier setting. For `disabled_capabilities` and `native_commerce` it does not.

**Update methods, Batch API and feed cadence.**

**Why limits exist.** Updates reach Meta through three routes: scheduled feed fetches, one-time uploads and the Batch API (many item changes in one request). Each route has its own throughput, so choosing the wrong one makes prices or stock lag `[I]`.

| Rule | Value |
|---|---|
| Items per Batch API request | At most 5,000 |
| Batch API calls | Up to 100 calls per hour, up to 5,000 items (stated in the pages this table is taken from; the Batch API reference pages read give no call limit, see section 5) |
| Processing time | Usually about 2 minutes; requests are asynchronous, so read the status and result to confirm each update worked |
| When to use Batch rather than single Graph API calls | When updating more than about 12 products at a time |
| Deleting through Batch | Always with a DELETE call to the API |
| Feed line size | At most 5 MB (5,242,880 characters) per line |
| Update feeds faster than every hour | Need the One-Time Direct upload method |
| Catalogs under 1 million items | Hourly updates need N primary replace feeds per hour; daily updates need N per day |
| Update Schedule | Changes only the items named in the feed; a Replace schedule rewrites the catalog |
| One-time upload from your computer | You choose Update or Replace, and can use both together |

Existing integrations built on Marketing API v26 keep working while v26 is supported `[M]`. (The removal of `/{catalog_id}/batch` in v27 is covered in 2.2.4.)

Rules that protect performance history `[M]`:
- Set out-of-stock items to `out of stock` instead of deleting them straight away, to keep ad learnings; delete discontinued products only after months.
- Avoid value flapping: do not let two update methods write different values to the same field, or buyers see different prices on repeat visits.
- A product set cannot be deleted by default while it is used in an active ad or shop collection. Adding `allow_live_product_set_deletion=true` to the delete request overrides that block. Use the override only after checking which ads would lose their products.
- Product-set cover images (collections): at least 600 x 600 pixels (no crop editing at that size), 800 x 800 or larger defaults to square, 1080 x 1080 recommended, JPG or PNG, up to 8 MB; the description has no minimum and a 200-character maximum. `integrity_review_status` can be `APPROVED`, `REJECTED` or `PENDING`.

**Quantity to sell, overselling and stock buffers.** Each customer order automatically lowers the quantity of the products it contains. After an order is acknowledged, you have a 30-minute buffer to update the quantity before the order is removed from the counter. At quantity 0 the product is marked out of stock and no more units can be bought `[M]`. The most effective way to avoid overselling is to pre-allocate stock to each sales channel. Fast-selling products usually need a higher out-of-stock threshold than slow ones. If you cannot fulfil an oversold order, cancel it with `reason_code` set to `OUT_OF_STOCK` `[M]`.

Worked example `[I]`: 10 units are in stock; a fast seller sells 4 units on Shops between two feed updates. If your own site also sells 8 units from the same pool, 2 units are oversold. Pre-allocating 5 units to Shops and 5 to the website makes the oversell impossible; a threshold of 3 on Shops would stop Shops sales at 3 units to leave a margin for sync delay.

**Generic feed files API: shipping, menus, reviews.** The Generic Feed Files API uploads non-product files for a shop `[M]`.
- `update_type` is required; set it to `create` for a new file upload.
- **Shipping profiles:** the profile name is required and usually not shown to buyers. `applies_to_rest_of_world` is required, as the strings `'true'` or `'false'`. Each shipping-zone country is a 2-letter ISO 3166-1 alpha-2 code; the `states` parameter currently works only for the United States. `has_free_shipping` is written in quotes as `'true'` or `'false'`; `cart_minimum_for_free_shipping` is an amount, a space and a three-letter ISO currency code (for example 30.99 USD), and when it is provided `has_free_shipping` must be `true`. `applicable_products` is ignored when `applies_to_all_products` is `'true'`.
- **Navigation menus:** JSON with a root and items inside; `resourceType` must be `collection`, `product` or `other`.
- **Reviews:** ingested only if the shop status has been visible within the past two days.
- `error_priority` optionally limits upload error results to `high`, `medium` or `low`.

**Localised catalogs, Instagram and related notes.**

- To find the catalog Instagram Shopping uses, open Settings, then Shopping in the Instagram app. Before creating Instagram Shopping posts, read the policy and accept the Terms of Service with your Instagram contact `[M]`.
- If main-feed items use several currencies, a tagged post can show mixed currencies to viewers worldwide. Localised catalogs usually localise currency, price and translated name or description `[M]`.
- The overrides API `keys` filter picks specific countries or languages, such as AE, US or DE `[M]`.
- You do not need several catalogs to advertise globally. When merging catalogs, do not change content IDs: that can reset event history for those products and hurt ad performance `[M]`.
- In Commerce Manager, the International coverage view shows localised data for every country and language at once, so you can spot missing localised fields. This matters because a shop can show only one currency: products priced in another currency are not shown in the shop `[M]`.
- Other catalog nodes: app and software items cannot be updated on the generic catalog node (use the Apps and Software node), and the apps-and-software edge cannot create product sets (use the Product Set node) `[M]`. The `limit` parameter on product-set edges sets the page size and is optional.
- Product deep links: for iOS, give iPhone or iPad app details only where they differ from the general iOS app `[M]`.
- A seller with no Business Manager can create one through Meta Help Center instructions. In developer mode, an app by default reaches only catalogs owned by the app's admins and developers `[M]`.
- A feed created with a schedule uploads on that schedule; a feed for direct uploads is created without one `[M]`.

**Articles and publications catalog fields.** For publisher catalogs the developer page gives these limits `[M]`: name (title) up to 200 characters; description plain text, not all capitals, up to 9,999 characters; `image_url` a JPG or PNG of at least 500 x 500 pixels; `url` starting `http://` or `https://`; price as a number plus ISO 4217 code with a period decimal; `brand` up to 100 characters; `date_published` as YYYY-MM-DD; `in_language` an ISO language code such as `en`; `author` up to 30 items of 200 characters; `content_rating` required for restricted audiences under the advertising policies; `user_rating` 0.0 to 5.0 with one decimal; `custom_number` whole numbers only; `video_urls` direct download links, up to 20. In a partial update only the fields in the request body change.

**Ads CLI and datasets.** Catalog and dataset commands in the Ads command-line tool need a business ID, looked up in a fixed order (flag, environment variable, ad account); if none is found the command asks for one. A business admin must first accept the Meta business tools terms of service before a dataset can be created. The creator automatically receives ADVERTISE, ANALYZE and EDIT permission on the new dataset, and the dataset must be connected to the ad account before conversion ad sets and ads can use it `[M]`. In the Ads MCP tools, deleting a video template also deletes every video it generated, and neither deleting nor cancelling can be undone; the event-source health tool reports match rate, setup issues and 28-day historical match rate statistics `[M]`.

**Categories: more mapping examples and one rule.** Give each item the most specific category possible; a category can be a taxonomy path or an ID number, and names are not case sensitive `[M]`. More mappings from Google category to Facebook category: 173 Hats to Clothing & Accessories > Clothing Accessories > Men's Accessories > Hats; 187 Shoes to Clothing & Accessories > Shoes & Footwear; 152 Digital Cameras to Electronics > Cameras > Digital Cameras; 2764 Baby Transport to Baby Products > Baby Transport; 1604 Clothing to Clothing & Accessories > Clothing `[M]`.

Sources: F16–F78; F79–F124; F125–F127; F128; F633, F649, F651, F654–F656, F664, F665, F676, F678–F680, F716–F719, F722–F727, F734, F737–F744, F755–F760, F762–F765, F768, F769, F771, F773–F775, F777, F779–F816, F819, F821, F824, F825, F827–F830, F832–F835, F840, F842, F848–F856, F873, F885–F916, F941, F942, F965; F1209–F1217, F1222–F1234, F1240–F1264, F1277–F1296, F1299–F1302, F1304–F1340, F1342–F1377, F1396–F1404, F1611–F1615, F1618, F1619, F1628–F1630

### 2.3 Catalog quality, diagnostics and review

**What it is.** Every upload is checked, and every item goes through policy review. Problems appear at three levels `[M]`:

| Level | Examples | Where |
|---|---|---|
| Feed (the whole upload) | Feed empty; file not accessible; HTML instead of a file; wrong number of columns; file too slow or too large | Data sources, click the feed, last upload summary |
| Item (a field fails) | Required field missing; invalid GTIN; price or currency missing or invalid; field entirely upper case; duplicate ID; ID conflicts with a group ID; invalid category; line too large | Same summary, then the product's Issues tab |
| Policy | Product breaks Advertising Standards (does not appear in ads) or Commerce Policies (does not appear in Shops and cannot be tagged); shown as rejected | Products tab, Filters, Issues |

In the API, feed errors are `fatal` (the item cannot be ingested) or `warning` (the field is skipped and the rest of the item updates). Meta's pages also say to verify warnings because some can block ingestion, tagging or purchase; the meaning depends on the warning type and is not tabulated `[M]`. Asynchronous feed and batch uploads can fail silently, so check the Diagnostics view per upload session regularly `[M]`.

Meta lists these as blocking issues: policy violations; out of stock; archived; hidden from Shops; image or video upload problems; broken links; a missing title, description, price, availability, link, condition or image link; description in capitals or equal to the title; ID conflicts with a group ID; missing identifier; missing size; currency different from the storefront's dominant currency; expired product; invalid price range; missing information for India `[M]`. Ads Manager's Delivery column can show an "Items invalid" warning or error `[M]`.

**Why the system behaves this way.** An ad is built from catalog fields at delivery. A product that cannot be built into a valid ad (no image, broken link) or that the policy review has not cleared is excluded rather than shown wrongly `[I]`.

**Review rules `[M]`.**
- Most edits to an approved product (title, description, image, other data) send it back to policy review and can make it temporarily unavailable; price, availability and internal-label changes update without review.
- Editing a rejected product sends it back to automatic review; a pending review is cancelled by an edit, so wait for the decision before editing again.
- Review requests: up to 5,000 products every seven days, up to 100 selected at a time; the same products cannot be resubmitted after a review unless edited.
- Reviews typically take a few days. One merchant reply claims approval of data-source products can take up to 48 hours (single reply, `[S]`).
- Rejected items never serve.

**Diagnostics in the API.** `GET /{catalog_id}/diagnostics` returns error counters; the `EVENT_SOURCE_ISSUES` type (updated daily, severity `MUST_FIX` or `WARNING`) lists issues such as the catalog not being connected to a Pixel or SDK, deleted items still being interacted with, invalid or missing content IDs, and no purchase events in seven days; video problems appear as `VIDEO_NOT_DOWNLOADABLE` `[M]`.

**Where you see it.** Commerce Manager: Data sources (upload summary, "Download issue report", unavailable when the file has more than 100,000 errors or the upload is old); Products, Filters, Status and Issues; Diagnostics; Ads Manager's Delivery column.

**Decision it drives.** The order of work: clear feed-level errors first (the whole file may be blocked), then item errors, then warnings; re-save the file on the host so the next scheduled fetch picks it up, or re-upload from Settings.

**Common mistakes.** Treating a warning as harmless; editing a pending-review item; archiving instead of marking out of stock (a merchant who archived out-of-stock products saw their ads keep running with 404 product links in one 2025 thread, `[S]`).

**Reading errors by severity and by route.**

- A product with an upload error is rejected from the catalog, so every upload error must be fixed `[M]`. A product that violates Commerce Policies is marked rejected and cannot be tagged or purchased `[M]`. Products with issues or certain statuses may be hidden from ads, the Shop and product tags `[M]`.
- **Item errors.** For one item, errors appear under the Issues tab of that item in the Product Catalog Items section `[M]`. One Help Centre page calls the place where the specific issues are listed the Actions tab of the product's details `[M]`; the two pages name the tab differently, so look for the list of issues on the product's detail view rather than for one tab name.
- **API.** The `errors` field of the Product Item API lists the non-fatal errors for an item. To see item errors through the Product Search API, add `errors` to the requested fields and filter by error type or priority `[M]`. Set `error_priority` to `HIGH` to filter fatal feed errors `[M]`.
- **Polling.** To find issues and show them to sellers, poll the diagnostics API every hour `[M]`. This matches the statement above that the `EVENT_SOURCE_ISSUES` type is updated daily and that per-session upload errors are in the Diagnostics view: the hourly poll is for upload and item issues, the daily type is for event-source issues `[I]`.
- **Silent failures.** Feed and batch uploads run asynchronously, so some items can fail without warning and must be checked regularly `[M]`.

**The Product Feed Debug Tool.** The Product Feed Debug Tool lets you paste a product feed and check it for errors and warnings `[M]`. Use it before scheduling a new feed, because a fatal feed-level error can block the whole file `[I]`.

**Diagnosing event matching: `event_stats` and `da_checks`.** The catalog signals quality guide names two fields, `event_stats` and `da_checks`, that can diagnose which content IDs fail to match `[M]`. Section 2.4 explains the match rate and bands; these fields are the API route to the list of failing IDs behind a low rate. Required parameters must be sent with each Pixel event so that a match can be made in the catalog to create a product audience `[M]`. Disconnecting an event source stops its signals from being matched against catalog products `[M]`, so a catalog that suddenly shows no matches should be checked for a disconnected source first `[I]`.

**Which surface shows a product: capabilities.**

**What it is.** A **capability** is a switch that says which surface may use a product. Meta states that all catalog products have the capabilities of the channels the seller is onboarded to, unless overridden `[M]`. If a seller is onboarded to Shops, its products have `mini_shops` as the default capability, so they show in Shops `[M]`.

**Where you change it.** The `disabled_capabilities` feed field hides individual products from Shops, Marketplace, Instagram product tagging and Advantage+ catalog ads; the value for Advantage+ catalog ads is `da` `[M]`. The pages found give only these two values (`mini_shops` and `da`) and do not list the values for Marketplace or Instagram tagging.

**Decision it drives.** Use it for a product that should sell in Shops but not be advertised (for example a product that fails ad policy but is fine for Shops), instead of archiving it `[I]`.

**Specific statuses and limits.**

- **Not eligible for Shops** means the product lacks a required element, such as complete product data, for Shops `[M]`.
- A failed Shops India check is a warning, but diagnostics can report it as an issue to fix `[M]`.
- The product category field applies only to ecommerce products, not to other catalog inventory types `[M]`.
- Discontinued products: section 2.2.4 notes the `visibility` value `staging`; the commerce-platform page on quantity to sell repeats the advice (set `visibility` to `staging` instead of deleting), so the doubt there that `visibility` is stale remains unresolved `[M]`.
- Restock out-of-stock products regularly (see quantity to sell in 2.2) `[M]`.

**Reading the products list in Commerce Manager.** The products list shows the total number of products at the bottom left and a Variants column with the number of variants per product (such as extra sizes and colours). Use Columns to choose displayed information, the search bar to find products by keyword or ID, AI product search to describe what you want instead of typing keywords, and Add filter to narrow the list. For a product with variants, expand its row first, then click the variant. A product's status is shown at the top of its details page, and its Actions tab checks for issues that may stop it appearing in ads or the shop `[M]`.

**Statuses that are easy to misread.**

- **Hidden in Shops** means you hid the product in your shop only; it can still appear in ads if otherwise eligible.
- **Not eligible for Shops** does not stop the product being used in ads `[M]`.
- An **Items invalid** warning or error can appear in the Delivery column of Ads Manager.
- Price issues listed are an invalid range, a price too high or too low, and a zero price; a mismatch between an item's currency and the storefront's dominant currency is also an issue; missing information for selling in India is an issue too `[M]`.
- Out-of-stock products do not appear in ads; they may remain in the shop marked out of stock `[M]` (2.2.4 gives the 56-day figure).

What to do: check Hidden in Shops before concluding that an item is missing from ads, because the two surfaces have separate rules `[I]`.

Sources: F129–F141; F142–F147, F104, F105, F110, F148; F149; F150, F151; F630, F647, F648, F836–F839, F841, F857, F863, F876, F877, F883, F936–F939, F941, F944, F951, F952, F967, F968; F1594–F1604, F1606–F1610, F1616, F1617, F1631, F1632

### 2.4 Matching events to items: content IDs and the catalog match rate

**What it is.** Advantage+ catalog ads show each person items from events they generated: the Pixel (or app SDK, or Conversions API) reports "this person viewed product X", and Meta must find product X in the catalog. The link is the **content ID** in the event, which has to equal the `id` in the catalog `[M]`. Events that cannot be matched cannot be used to show relevant products `[M]`.

**Why the system behaves this way.** Meta does not read the web page to find out what the visitor looked at. It receives a short event message and a code. If the code is not a row in the list, there is nothing to show `[I]`. This is why the most common failure is not a broken Pixel but a code that differs by a character, a format (`SKU-123` versus `123`), a deleted product, or a variant ID in one place and a parent ID in the other.

**The events and parameters.**
- Required standard Pixel events for a product catalog: `ViewContent`, `AddToCart`, `Purchase` `[M]`. Commerce Manager can show and match more events (`InitiateCheckout`, `Search`, `Lead`, `AddToWishlist`, `Subscribe`) depending on product type `[M]`. Whether `InitiateCheckout` is required is not stated by any Meta page found; Meta's AI business assistant adds it, which is `[A]`. Other catalog types (hotels, flights, vehicles) need different events (see 2.11).
- Each event must carry `content_ids` (one ID or an array; note the trailing "s") or `contents` (an array of objects with `id` and `quantity`); one of the two is required `[M]`.
- `content_type`: `product` when the IDs are item IDs, `product_group` when they are group IDs (`item_group_id`). Meta's Help Centre describes it as optional on Pixel events, but the developer FAQ says it must be `product` or `product_group` and match the IDs. In practice it is required, because a mismatch breaks matching `[M]`.
- For app events the SDK names are `ViewedContent`, `AddedToCart`, `Purchased` (all three required) `[M]`.
- Meta's behaviour with `product_group`: with `content_type` set to `product` the ranking is never rebuilt; with `product_group` it depends on the matched daily events `[M]`.

**Worked example `[I]`** (the shape of the events follows Meta's parameter rules; the numbers are invented). A shop sells the T-shirt from 2.2.3. Its catalog has `id` `tee-S-red` with `item_group_id` `tee-shirt`.

1. A visitor opens the small red T-shirt page. The Pixel sends `ViewContent` with `content_ids: ['tee-S-red']` and `content_type: 'product'`. Meta finds a row with that `id`: matched.
2. The visitor buys it. The Pixel sends `Purchase` with `contents: [{id: 'tee-S-red', quantity: 1}]`, `content_type: 'product'`, plus the purchase value and currency described in [02-signals](02-signals.md). Matched.
3. A badly configured site sends `ViewContent` with `content_ids: ['tee-shirt']` (the parent) and `content_type: 'product'`. There is no row with `id` `tee-shirt`; the event is unmatched. Sending `content_type: 'product_group'` instead would tell Meta the ID is a group ID, which matches `item_group_id`.

**Formula.** Catalog match rate = matched events ÷ total events for that event type, over the last 28 days. Worked example `[I]`: 1,000 ViewContent events in the window, 870 with content IDs that exist in the catalog: 870 ÷ 1,000 = 87%.

**Bands in Commerce Manager** (Catalog tab, Events) `[M]`:

| Rate | Label |
|---|---|
| 90% or higher | Optimised, no action |
| 75% to under 90% | Could be improved |
| Under 75% | Very low |
| (none) | "No recent events": no product interactions in the last 28 days |

The example above (87%) falls in "could be improved". Meta's help pages phrase it as a recommendation: above 75%, ideally above 90% `[M]`. Programme targets are separate: collaborative ads 95% or higher; product set optimisation (see 2.5) 90% ideal and 70% minimum `[M]`. No Meta page states a rate below which delivery stops or is limited.

**Reporting details.** The rate covers the last 28 days with up to 48 hours' delay. Commerce Manager shows lower event counts than Events Manager because it counts only events matched to a product in that catalog. When several catalogs share a Pixel, each can show a lower rate; Meta shows a second rate counting events matched to at least one connected catalog, and recommends keeping all products in one catalog. The rate pauses if no ads run from the catalog for 28 days (the Events tab says so; "Resume matching" or running ads restarts it). Viewing it needs at least Partial access to the catalog and to the Pixel or SDK `[M]`. The Marketing API `event_stats` report covers "last month" per event, source and device; whether it is the same report as the 28-day rate is not stated `[M]`.

**Checks you can run.** In the API, `GET /{pixel_id}/da_checks` returns passed, failed or unavailable for `pixel_missing_dpa_event` (no ViewContent, AddToCart or Purchase in 24 hours), `pixel_missing_param_in_events` and `pixel_decline` (events below half the weekly average); apps have `app_missing_dpa_event` and `app_missing_param_in_events` `[M]`. Commerce Manager lists match-rate issues under Critical issues and Warnings with a "How to fix" link; the Test events tool in Events Manager and the Meta Ads Data Advisor Chrome extension can check ViewContent, AddToCart and Purchase `[M]`. Low-traffic sites may simply not send enough events `[M]`.

**Causes of a low rate named by Meta.** Event set-up issues; IDs that do not match, including format differences; products deleted or never added; events for products outside a shared segment; group IDs sent instead of variant IDs (collaborative ads) `[M]`.

**Decision it drives.** A rate in the bands above 90% needs no work; below 75%, fix IDs before spending on creative, because products without matches cannot be personalised `[I]`.

**Common mistakes.** Fixing the feed IDs without changing the Pixel (or the reverse); sending parent IDs with `content_type` `product`; viewing the rate on a catalog that has no connected Pixel; confusing catalog match rate with Event Match Quality, which scores customer data and is a different thing.

**What Meta says a high match rate gives.** A Meta page states that a high match rate means most product events on the website or app can be matched to catalog products, so ads can show the most relevant products `[M]` ([source](https://www.facebook.com/business/help/1183006658734497)). No page found says it enables shops or the machine learning of dynamic ads.

Sources: F3, F152–F164, F17, F165–F174, F61; F175–F177, F144, F120; F178, F179; F180 (AI answer).

### 2.5 Product sets

**What it is.** A group of catalog products used to choose which products an ad promotes and to feature collections in a Shop. Every catalog has "All products", which cannot be edited, duplicated or deleted `[M]`. At ad-set level the API requires `promoted_object.product_set_id` to promote a set `[M]`.

**Why it behaves this way.** The set limits the pool Meta can choose from per person. A narrow set is a hard limit on what can be shown, so the system has fewer options to find a match `[I]`. Meta's advice is therefore to use the largest set possible and avoid very narrow filters `[M]`.

**Filter sets and manual sets.**
- Create under Catalog tab, Sets, Create set. With "Use filters that will regularly update the set with matching products" on, the set updates automatically: products are added and removed as they meet the criteria, so a set can shrink without notice when catalog data changes `[M]`.
- Several filters combine with "All filters" or "At least one filter"; choose deliberately `[M]`.
- Operators: Is; Is any of these; Is not; Contains; Does not contain; Starts with (Google product category only); Is greater than; Is greater than or equal to; Is less than; Is equal to or less than (numeric attributes); Is present; Is not present `[M]`.
- Text matching: "Contains" matches whole words only ("board" does not match "skateboard"; plurals do not match singulars; "women's" does not match "women"); filters are not case sensitive; a filter on an attribute you never supplied has no effect `[M]`.
- For custom filters use internal labels and custom numbers; Meta prefers internal labels because they change without policy review `[M]`.
- A manual set: turn the filter toggle off and tick products or bulk-add by content or group ID; turning filters off later and selecting manually deletes the filters. Manual sets are not available for travel, vehicles, property or local products and services `[M]`.
- Filtering "in stock" is unnecessary for ads, because out-of-stock products are already excluded `[M]`.
- "Add recommended products" (Commerce Manager only) adds bestsellers or products with conversions in the last 14 days even if they do not match the filters `[M]`.
- A set used by an active campaign cannot be deleted; editing a set during a live campaign is not recommended because performance can drop while the audience updates `[M]`.

**Minimum sizes.** A running collection ad needs at least 4 products and a carousel at least 2, counted as unique, valid products (variants count as one; products sharing the same image count as one; out-of-stock, archived or rejected products do not count). If a set drops below the minimum the ad may pause with an error that the set has too few products `[M]`.

**"Include other products from catalog".** Applies only to Advantage+ catalog ads and Shops ads. It appears only when the chosen set holds under 60% of catalog products ("All products" is never eligible). Effect: products in the set appear more often, but delivery may show other relevant catalog products; Meta recommends avoiding creative highly specific to the products in the set when it is on `[M]`.

**Product set optimisation (PSO).** A developer-documented option for retail media networks (RMNs, retailers that sell advertising to the brands they stock): it targets product sets and pools budgets; at ad-set level the Ads Manager box reads "Prioritize conversions of products in this set instead of your entire catalog"; it works with value optimisation and the objective `OUTCOME_SALES`; target match rate above 90%, minimum 70% `[M]`. For multi-brand campaigns the brand budgets (Beta) must sum to the ad-set daily budget, and the ad set's start time should be at least 72 hours after creation `[M]`.

**Where you see it.** Commerce Manager, Catalog tab, Sets; Ads Manager, ad set, "Promoted products". The set-size indicator is not available when a set is created from Ads Manager `[M]`.

**Decision it drives.** How to split products. Meta's guidance leans to few, large sets. Splits that practitioners and creators use (by category, margin band, price range, bestsellers) are in section 3.

**Common mistakes.** Building a set so narrow it falls under the minimum; a "Contains" filter that fails on plurals; forgetting that filter sets change when feed data changes; editing a live set.

Sources: F181–F188, F44, F189–F209; F210, F211, F179, F212–F218; F219–F223.

### 2.6 Advantage+ catalog ads: choosing products, prospecting versus retargeting

**What it is and how products are chosen.** Each person is shown the catalog products most relevant to their interests, intent and actions online; Meta chooses per person from Pixel, SDK or on-platform events `[M]`. Meta lists the benefits as retargeting (viewed or added to basket but did not buy), prospecting (a broad audience that has not purchased or visited), cross-sell and upsell, and catalog creative options `[M]`. Meta's AI assistant adds that the product is chosen per person and not fixed; that is `[A]`. Meta publishes no detail of the selection model for catalog ads beyond this.

**Objectives and set-up.** Product media can run on Sales, Traffic, Engagement, Leads or App promotion; choose "Product media" as creative source `[M]`. In a Sales campaign "Product data" is on by default when a catalog exists. Meta recommends turning Advantage+ catalog ads on at campaign level and selecting the catalog there, then choosing a product set at ad-set level under "Promoted products" `[M]`. The current objective is Sales, written `OUTCOME_SALES` in Meta's programming interface; parts of the developer reference for catalog ads still use the older name `PRODUCT_CATALOG_SALES`, while its pages on Shops ads and product set optimisation use `OUTCOME_SALES` `[M]`. A catalog ad created through the API starts paused `[M]`.

**Retargeting.** An audience of people who viewed products or added to basket, within a retention window; Meta says to extend the window to 30 or 90 days to enlarge the audience, and gives, as its retargeting example, people who viewed products in the last 3 to 5 days and did not buy `[M]`. Meta suggests segmenting by time since last action and creating an ad set for each segment so bids can differ (viewed yesterday versus 14 days ago) `[M]`. The AI assistant's "14 to 30 days" example is `[A]`. Meta publishes no catalog-specific retargeting window beyond these.

**Prospecting.** A broad audience; Meta says to avoid too many behavioural and interest criteria, to optimise on standard events including purchase, add to cart and registration, and to use creative for new customers (a carousel intro card can introduce the brand) `[M]`.

**Exclusions and audiences.** Meta recommends excluding people who purchased in the last 10 days (unless cross-selling) and not excluding all website visitors, since including some helps relevance `[M]`. In the audience controls this appears as Exclude these custom audiences `[M]`. One Meta for Business page says the catalog can run prospecting and retargeting "without constraints"; the Help Centre recommendation to exclude purchasers is the recommendation to follow; it is not a rule `[M]`. Advantage+ audience, audience controls and suggestions work as in [05-audiences](05-audiences.md).

**Worked example `[I]`.** A shop's catalog ad set targets people who viewed a product in the last 4 days, excluding purchasers in the last 10 days. A visitor viewed a jacket on Monday and bought on Tuesday. From Tuesday until the following Friday she is excluded from the retargeting ad set, so no ad promotes the jacket she already owns; on day 11 she can enter again, for example for cross-sell.

**One campaign or several.** Retargeting, prospecting and cross-sell run as separate ad sets, each with its own product set and dataset (the AI assistant's answer, `[A]`); the developer documentation shows each audience type as its own ad set `[M]`.

**Formats.** Single image or video; carousel (at least two cards, each with its own headline, description, link and call to action); collection (cover image or video, at least four products, full-screen Instant Experience). Meta may show a carousel as a slideshow video when likely to improve performance `[M]`. Collection with several languages and countries requires Facebook Feed `[M]`. From March 2026, single media and catalog collection ads on Facebook Feed no longer show a URL in the footer `[M]`. In Ads Manager the collection format may be hidden in Ad setup and found under Ad creative, Format display options `[M]`. Catalog fields (title, price) are inserted into copy with the + control in Primary text, Headline and Feed link description `[M]`. Advantage+ catalog ads became available on Threads in October 2025 (image and image-carousel only) `[M]`.

**Placements.** With Advantage+ placements on, the label "Advantage+ on" shows; excluding any placement turns it off. Since API v24.0 (8 October 2025) Sales and Leads campaigns may spend up to 5% of budget on excluded placements when the system expects better results `[M]`. From API v26.0 (29 July 2026) Instagram Explore Feed is no longer available through the API; Advantage+ placements need no action `[M]`.

**Learning.** Meta's general rule applies (about 50 results within 7 days of the last significant edit, [01-system-model](01-system-model.md)); no separate catalog-specific threshold is published, apart from the separate Shops ads rule (17 website and 5 Meta purchases in 7 days). Meta states no catalog-specific learning exit; vendor figures are in section 3.

**Decision it drives.** Which audience type to run and how large a product set to give each; whether to exclude purchasers (Meta says yes, with a 10-day example).

**Common mistakes.** Excluding all website visitors from prospecting; running retargeting with a 90-day window and no purchase exclusion; reading a high retargeting ROAS as proof of lift (see 3.5); choosing a set so narrow that a person has nothing to be shown.

**Image size for catalog ads.** The field table in 2.2.3 gives `image_link` as JPEG or PNG, at least 500 × 500 pixels. For Advantage+ catalog ads the developer page says product feed images must be at least 600 pixels in width and height `[M]`. A product image too small for Instagram creates no error, but Instagram does not deliver the ad with it `[M]`. Both numbers are true: 500 is the feed's acceptance size and 600 is the size at which Advantage+ catalog ads can use the image `[I]`. What to do differently: supply images of at least 600 × 600 pixels, because an image between 500 and 600 passes the feed check yet can silently lose Instagram delivery.

Non-square images are cropped when displayed `[M]`. Instagram Stories catalog ads are cropped to 1:1 whatever the original size (2.7); Meta's guides also say that Facebook image ads with flexible aspect ratio off center-crop 1:1 or 4:5 images to 1.91:1 `[M]`. With the adapt-to-placement opt-in, 9:16 and 4:5 catalog images are used as full-screen images in supported placements `[M]`.

**How a product is chosen from a group.** When products are grouped by `item_group_id`, Meta selects one item from the group based on the Pixel or app signal `[M]`. This is why the content ID must match, and why a variant-level ID in the events lets the ad show the exact size or colour the person looked at `[I]`. Create product sets containing only products relevant to the ad `[M]`. The content ID, identifier and 100-character rules in 2.2.3 and 2.4 apply.

**Instagram delivery of Facebook Feed catalog ads.** An Advantage+ catalog ad built for Facebook Feed can also be delivered on Instagram. Two limits apply `[M]`:
- Even if the ad uses certain features, it is delivered on Instagram, but creative tools, overlays and fixed cards do not appear there.
- The ad is not delivered on Instagram Stories if it contains map cards, videos from the catalog, category cards or collections, or if it has the `STORE_VISITS` objective.

Other Instagram limits `[M]`: likes and comments on Advantage+ catalog ad posts on Instagram cannot be retrieved; the Instagram post URL is not available for creatives that use `template_data` in `object_story_spec`; previewing with `additional_image_index` requires passing the whole `object_story_spec` to `/generatepreviews`. A template creative for catalog or travel ads is built by setting `template_data` under `object_story_spec` `[M]`.

Decision it drives: if your reporting or social proof depends on Instagram post engagement, catalog ads cannot supply it, so measure through the ad's own results `[I]`.

**Catalog ads on Threads.** Advantage+ catalog ads reached Threads in October 2025 with image and image-carousel formats only (see Formats above). The developer page gives the complete rules `[M]`. As of December 2026 these are described as current limits, with no end date stated.

| Topic | Rule |
|---|---|
| Delivery | The ad set must include both `instagram` and `threads` under `publisher_platforms` |
| Template creative | Set `template_data` under `object_story_spec` for `threads_stream` |
| Formats | Only single images and image carousels; `carousel_images_single_item` and `carousel_images_multi_items` render as a single static image and an image carousel |
| Not supported | Slideshow, video and static card creatives; engagement actions (reply, quote, save, share) are disabled; the objective `OUTCOME_APP_PROMOTION` |
| Parameters | All Advantage+ catalog creation parameters are supported with the same behaviour as Instagram, except where noted |
| Videos | Never rendered; always product images, even if the catalog has videos, the format option is video or slideshow, or `media_type_automation` is `OPT_IN`; `preferred_video_tags` is ignored |
| Image choice | Looks for images in a category first and falls back to a 2 × 2 collage by default |
| Static cards | A card placed before all the ads (entry card): not delivered to Threads. A card placed after all the ads: delivered, but the card is not shown |

Worked example `[I]`: a catalog ad uses a video format with `media_type_automation` set to `OPT_IN`. On Instagram a catalog video can appear; on Threads the same ad shows a single image or an image carousel taken from the catalog images, so the creative you approved on Instagram is not what Threads viewers see.

**Call to action, product-set targeting and media options.**

- If `call_to_action` is not provided, a Learn More button is created by default and links to the product URL; if you set one, it must be a call-to-action type compatible with Advantage+ catalog ads `[M]`.
- To promote products from a product set, set `product_set_id` in `promoted_object` at the ad set level `[M]`.
- Opting in to `media_type_automation` displays catalog videos together with images in supported placements `[M]`.
- Collection ad cover media defaults to an Advantage catalog video unless you set a custom image or video. With the default, Meta generates a personalised catalog video for each person who sees the ad `[M]`.
- Advantage+ catalog ads accept video creatives, such as branded or customer-demonstration videos, not only static images `[M]`. Instagram in-stream video ads stopped being available after 21 March 2022 `[M]`.
- `disabled_capabilities` with the value `da` removes a product from Advantage+ catalog ads (see 2.3) `[M]`.

**Retargeting for automotive inventory ads.** Page events for retargeting apply only to Automotive Inventory Ads with an on-Facebook destination `[M]`. The documentation's example audience covers the last 30 days with a retention window of 2,592,000 seconds `[M]`. Check: 30 days × 24 hours × 3,600 seconds = 2,592,000 seconds `[I]`.

Sources: F2, F224–F226, F3, F4, F227–F232, F163, F15, F233–F242, F173, F243–F248; F11, F249, F210, F250–F256, F178; F257–F261; F262–F267 (AI answer); F268; F659–F663, F923, F946, F948, F961, F963, F967, F971–F998

### 2.7 Catalog creative tools

Creative principles (formats, testing, fatigue) are in [06-creative](06-creative.md); this section covers what is specific to catalog ads.

**Advantage+ creative enhancements for catalog ads.** In the Advantage+ creative section, Edit offers dynamic overlays, image touch-ups, standard labels and background generation. If a catalog image template is selected, background generation and dynamic overlays must be turned off `[M]`. Since API v22.0 (21 January 2025) the "standard enhancements" bundle cannot be opted into as a whole; features are opted in one by one `[M]`.

**Dynamic overlays.** Text banners drawn on the product image at delivery, from catalog fields. What it is: a banner for Price, Strikethrough price (sale price with the original crossed out), Percentage off, or Free delivery. Why it works: the banner is rendered per product from the feed, so it updates when the price does `[I]`. Facebook Feed only; path: Ad setup, Advantage+ creative, Edit, "Add dynamic overlays", Customise `[M]`. Data requirements: a `sale_price` for the strikethrough and percentage overlays; free delivery needs `shipping` with price `0.0` for a whole country (not a region) `[M]`. Shapes: rectangle, pill, circle, triangle; text limits (currency symbol and spaces count, so "£5.99" is five characters): rectangle 13, pill 13, triangle 6, circle 6; with a strikethrough each price is limited to six characters `[M]`. "Always show" overrides the automation and always displays the overlay on Facebook Feed (from March 2026 that includes the Friends tab) `[M]`. Worked example: with a circle overlay, a price of "$129.99" is seven characters and exceeds the limit of six `[I]`.

**Frames and image templates.** Frames (a border or logo around the image) are being replaced by image templates; Meta says frames will be unavailable from early 2027 and recommends switching now; frames are not available for Instagram placements `[M]`. An image template is a saved design (backgrounds, badges, price tags, overlays) applied to product images at delivery. It is built only in Commerce Manager (catalog, Image templates, Create), starts at 1:1, and has layers: product (required; image 0 is the main `image_link`, 1 to 3 the `additional_image_link` images), catalog field, image, text, sticker and background. Layers can be conditional on an attribute (for example price). Meta advises building 1:1, 4:5 (Feed) and 9:16 (Stories and Reels) versions `[M]`. To apply one: Sales campaign, Product data on, catalog selected, creative source Product media, Ad creative, Image template, Choose template; keep Image touch-ups on so 4:5 and 9:16 templates reach every placement `[M]`. In the API there is no call to create or list templates, only to attach, change or remove one on a creative (`image_template_id`); creative is immutable, so a replacement creative must include the template ID again to keep it `[M]`.

**Image cropping.** Commerce Manager, Settings, Catalog: "Fill frame with image" (default; zooms in), "Show entire image in frame" (adds white space) or "Crop and resize image to fit frame". Image touch-ups or templates override it `[M]`. Mixed aspect ratios in a catalog can be auto-adjusted in a carousel; supply one ratio (1:1 or 4:5) to prevent it. Instagram Stories ads from catalog ads are cropped to 1:1 whatever the original size (API) `[M]`. Full-screen 9:16 display needs the "Adapt to placement" option and a 9:16 image; the feed supports tags such as `STORY_PREFERRED`, `REELS_PREFERRED` and `ASPECT_RATIO_4_5_PREFERRED` to say which image goes where `[M]`.

**Product video.** Where a catalog item has a video, Meta shows the image or the video according to which the person is more likely to respond to; an item without a video shows its image. A developer page also describes the video replacing the hero image when that is likely to improve cost per result `[M]`; this wording differs and should be checked against the live product before it is relied on. The "Allow product video" setting was removed from ad setup for new ads so product videos show automatically (no date stated); older or duplicated ads may still show it `[M]`. Requirements: a downloadable video URL per product (a direct file, not a player page, otherwise the error `VIDEO_NOT_DOWNLOADABLE`), up to 200 MB, up to 20 links per product, 4:5 recommended for `video[0]`, 20 or more products recommended; it replaces only the hero media, not product thumbnails or a static hero `[M]`. Meta downloads and reviews a video only when the item gets a Pixel fire or app event or is picked for recommendation `[M]`. Meta's coverage guidance (not a rule): start with about 30% of impressions on video; for sets of 1 to 100 products, about 20% of products with video; 101 to 500, about 12%; 501 to 2,000, about 6%; 2,001 to 10,000, about 2%; 10,001 to 50,000, about 1%; over 50,000, under 1% `[M]`. Remove promotion or seasonal videos after the campaign `[M]`. Carousel slideshows need multiple images for at least 100 items or at least 20% of items in the set, and play on Facebook only (Instagram and Audience Network show static images) `[M]`.

**Product extensions, product showcase and category creative.** A product extension shows catalog products beneath a static single image or video when likely to help; it needs a Sales or Traffic objective, a single image or video, and a catalog, and is opted in with `enroll_status` `OPT_IN` `[M]`. A product showcase is brand hero creative plus dynamically surfaced catalog products. From API v27.0 (4 November 2026) Meta may switch Product showcase on by default for creatives without extension settings when it is highly confident a product set matches; it is not applied to existing ads and can be opted out `[M]`. Category creative shows a smaller creative set grouped by one feed column (brand, `product_type` or Google category) and needs at least four unique values; deleting a category is not supported `[M]`.

**Where you see it.** Ads Manager, ad level: Ad setup and Ad creative; Commerce Manager: Image templates, Settings.

**Decision it drives.** Which overlay and image template to use, whether to supply videos, and how to feed Stories and Reels placements the right aspect ratio.

**Common mistakes.** Turning on overlays together with an image template; changing an image without changing its URL; putting a player-page link in the video field; building templates only at 1:1 and losing full-screen placements.

**Extra product images and the template setting that delivers them.**

**What it is.** A catalog item has one main image and may carry extra images. In a feed the main image is the `image_link` column; the extra ones go in `additional_image_link` (in the API the same data appears as `image_url` and `additional_image_urls`). The default image of an ad comes from the main image, and other images are taken from the extra ones `[M]`.

**Why it matters.** Extra images are not shown just because they exist. They are delivered only when the ad template creative sets `additional_image_index`, a number saying which extra image to use `[M]`. If you set it, the creative that results must be at least 600 pixels wide and 600 pixels high `[M]`. The main image needs at least 500 × 500 px (2.2.3); the 600-pixel minimum above is the figure for extra images used this way.

**How many extra images.** Meta's pages give 10, 20 or 50 (2.2.3). Two more pages repeat the first two figures: a commerce-platform best-practice page says up to 10 extra images with `additional_image_link`, and the articles and publications reference says up to 20 additional image URLs `[M]`. The figures are still not reconciled (see "What is not known"). Do not assume 50 until a page states it for your catalog type.

**Decision it drives.** If you want a template or ad to use the second or third photo of a product (a back view, a detail shot), supply the images at 600 × 600 px or larger and set the index in the ad template.

**Common mistake.** Adding extra images to the feed and expecting them to appear without setting `additional_image_index`.

**Media uploads, previews and the Media tab.**

- **Upload limits.** A Meta page about catalog creation through its Ads connector (an MCP server, a tool interface that lets an AI assistant call Meta's ad tools) states that catalog media uploads accept images up to 30 MiB and videos up to 500 MiB, and that no ad account is needed `[M]`. These sizes are far above the feed limits in 2.2.3 (8 MB for `image_link`, 200 MB for product video). The page does not say whether the larger limits apply to the feed fields; treat them as limits of that upload tool only `[I]`.
- **Previews.** An existing ad can be previewed by passing an `ad_format` option together with the ad or ad creative ID to the Ad Previews API; catalog creatives are previewed the same way `[M]`.
- **Media tab.** In Commerce Manager the product's Media tab shows the product's images and videos `[M]`.
- **Hero image or video.** In Ads Manager, under Advantage+ creative, clicking "add catalog items" adds a hero image or video to a catalog ad (Meta announcement of 7 May 2024) `[M]`. The same announcement says Advantage+ creative optimisations for video ads on Reels or the mobile apps use a 9:16 (tall) ratio when visual touch-ups are used, and that text overlay on ad images offers about twelve popular fonts `[M]`. These are 2024 statements about Advantage+ creative generally; it is not stated whether the font choice applies to catalog dynamic overlays.

**Image templates in the Marketing API: access and previews.** There is no API call to create or list templates, and a replacement creative must carry the template ID again; the developer pages state both points `[M]`. They add these rules.

1. **Who can use it.** Image templates exist only for businesses that have a product catalog, and Meta must enable them for the business that owns the catalog. If they are not enabled, the write request is rejected; the page describes the feature as having limited availability `[M]`.
2. **What the value must be.** `image_template_id` is the numeric string ID of a saved template that belongs to the catalog powering the ad. The caller must have access to the catalog that owns the template, otherwise the write is rejected `[M]`.
3. **What you can do.** You can attach an existing saved template to a creative or remove it. You cannot create, edit, delete or list templates through the API; that is done in Commerce Manager `[M]`.
4. **Reading it back.** A creative that has no template returns `product_media_metadata_spec` without an `image_template_id` field. A request to `GET /AD_ID/previews` shows the linked template with no extra parameter `[M]`.
5. **Previewing a template before the ad exists.** `generatepreviews` renders only the creative spec you send, so to see a template you must include `image_template_id` in that spec `[M]`.

Worked example `[I]`: you copy a live creative to change its headline. Creatives cannot be edited, so the copy is a new creative. If the copy omits `image_template_id`, the new ad runs without the template; preview shows the plain product image. Add the ID to the new spec and the preview shows the template again.

**Common mistakes.** Sending a template ID from another catalog; calling the API from a business Meta has not enabled; previewing with `generatepreviews` and leaving the ID out.

**Advantage+ creative for catalog in the API.**

**What it is.** Advantage+ creative for catalog is the API route to catalog ads whose layout Meta fills from a product set. Before using it, complete steps 1 and 2 of the Advantage+ catalog ads setup `[M]`. A call must contain three objects: `product_set_id` (which products), `template_data` (the card layout) and `asset_feed_spec` (the assets and text options) `[M]`. `template_data` has required fields, including `multi_share_end_card` (whether the final card of a carousel shows the end card), `link` and `call_to_action` `[M]`.

**Instagram Stories.** `showcase_card_display` can be set to `NONE` instead of `AUTO`; the Stories ad then shows the 9:16 image of the first product `[M]`. Stories ads built from catalog ads are otherwise cropped to 1:1 whatever the size; this setting is the documented way to ask for the tall image `[I]`.

**Fields that cannot be sent together.** Because a template reads catalog fields, some pairs are mutually exclusive `[M]`:

| Do not combine | Why it matters |
|---|---|
| `product.price` with `product.current_price` | Two price fields for one slot |
| `product.description` with `product.short_description` | Two description fields |
| two or more of `hotel.base_price`, `hotel.sale_price`, `hotel.total_price` | Hotel price slot |
| `vehicle.price` with `vehicle.sale_price` | Vehicle price slot |
| `vehicle_offer.amount` with `vehicle_offer.price` | Offer price slot |

**Instant Experiences for catalog ads.**

**What it is.** An Instant Experience (the "full-screen" collection layout) is a full-screen page that opens inside the app when a person taps an ad. Collection ads use one. This section is the developer rule set for creating and attaching one `[M]`.

- **Permissions.** Creating and managing them needs the `pages_manage_ads` permission and the ability to perform the `ADVERTISE` task on the Facebook Page `[M]`.
- **Dialog.** The Instant Experiences dialog (the pop-up builder) creates one only if the logged-in user has the needed permissions. To avoid errors the user must belong to the business and have create-ads permission for the Page `[M]`. `page_id` is required and links the experience to a Page; `canvas_id` is optional and used to edit an existing experience; `canvas_id` is required for the preview dialog `[M]`.
- **Attaching.** The ad creative for an Instant Experience uses the existing experience's `CANVAS-LINK` `[M]`.
- **Placements.** Ads that use Instant Experiences cannot run on Facebook Stories. On Instagram they are available for Feed and Stories, and if Stories is chosen it should be the only placement `[M]`. The API has only limited availability for Instagram `[M]`.

**Decision it drives.** Whether your developer or agency account has the Page task and permission before you start; without them the dialog does not create the experience `[M]`.

**Image templates through the API.** `image_template_id` must be a numeric string resolving to an existing saved template. Ads Manager lets you apply an existing template to an ad but not create or edit templates `[M]`. Creative content cannot be edited: to change it, create a replacement creative and attach it to the ad by posting its `creative_id` to the ad. Changing only status or budget needs no template field. Read `image_template_id` back after saving to confirm the template attached. Failures: code 100 for a failed write, "not a valid template id" for a malformed or non-numeric ID, a does-not-exist error for an unknown ID `[M]`.

**Advantage+ creative settings for catalogs.**

| API field | Ads Manager label | Effect |
|---|---|---|
| `adapt_to_placement` | Image touch-ups | Opt-in by default; fits images to the placements predicted to work best; 4:5 and 9:16 enabled by default. With no native image the image may be cropped, padded or both |
| `dynamic_partner_content` | Dynamic partnership ads | Shows active partnership ads from other campaigns in a collection with catalog items, without affecting those campaigns |
| `add_text_overlay` | Add Dynamic Overlays | Adds catalog item information as overlays |
| `hide_price` | Hide price | Hides price when likely to improve performance |

`enroll_status` accepts only `OPT_IN` or `OPT_OUT`. Under `asset_feed_spec`, `optimization_type` is required and must be `FORMAT_AUTOMATION`; `multi_share_end_card` is `true` when the carousel end card is used. Descriptions: up to three options, one free-form at most (it counts toward the three), each with one template tag at most, and a tag cannot be reused in another option; the first option is also listed under `description` `[M]`.

**Instant Experiences by API.** Creating one needs the Page ID; reading needs its CANVAS-ID; updating requires it to be unpublished, plus CANVAS-ID and element IDs; publish by POST with `is_published` true; delete an element with DELETE and its ID `[M]`. Templates have a fixed layout with replaceable content; the Get New Customers template has API ID 133471657203838 and the AR Experience template exists only in Ads Manager. A Button needs `button_style`; a Photo should use an already-uploaded Page photo. An empty dialog response means the viewer closed it early. An engagement audience uses the CANVAS-ID as `object_id`. On Instagram several elements are only partly supported: swipe-to-open footers show as Tap to open; carousel photos cannot link to other experiences and render as fit to width; buttons cannot link to another experience or the App Store; text has no right-to-left support, video no 360, and store locators are unsupported `[M]`.

**Instagram and Threads media rules, and previews.**

| Rule | Value `[M]` |
|---|---|
| Caption, Instagram-only | Up to 2,200 characters; longer returns an error at creation. A combined Instagram and Facebook ad over 2,200 is created but not delivered on Instagram |
| Minimum width | 600 px for any image or video |
| Feed ratio | 1:1 recommended; 1.91:1 to 4:5 supported |
| Stories ratio | 9:16 recommended; 1.91:1 to 4:5 supported; videos cannot be cropped, images can |
| Video length | 3 to 60 seconds; loops on Instagram, plays once on Facebook |
| Video file size | Up to 2.3 GB before upload, plus an unstated internal limit after compression; check `is_instagram_eligible` |
| Default cropping, no spec | Instagram crops wider than 1.91:1 to 1.91:1 and taller than 4:5 to 4:5 |

Catalog-specific crops differ: catalog ads on Instagram Stories are cropped to 1:1 whatever the original, while Facebook image ads with flexible aspect ratio off center-crop 1:1 or 4:5 images to 1.91:1 (both true, on different surfaces) `[M]`. The product description does not appear on Instagram, only on Facebook. For Threads, the ad set needs the `threads_stream` placement with Instagram stream also chosen; `single_video` delivers as a single image and `carousel_slideshows` renders each item as a static image. To preview before creative exists, supply the creative's `object_story_spec` plus `instagram_user_id` and `page_id` (and `threads_user_id` for Threads). Which Instagram placements an objective offers depends on its conversion location `[M]`.

Mistake to avoid: designing 9:16 video for an Instagram Stories catalog ad and expecting it uncropped; images there are cropped to 1:1 `[I]`.

**Text generation.** On 7 May 2024 Meta said text generation now creates headline variations as well as primary text, and was testing text that reflects a brand's voice (a test, not a general release) `[M]`.

Sources: F269, F26, F27, F37, F42, F270–F287, F233–F236, F240; F288–F320, F149, F321–F329; F330–F334; F1007, F1012, F1014–F1050, F1160; F1447–F1519, F1573–F1593, F1605, F1642, F1643

### 2.8 Shops and the move to website checkout

**What a Shop is.** A storefront on Facebook and Instagram; you tag catalog products in posts, and customers browse tagged content (including the Explore tab). A shop is required for Shops ads. Ads can carry product tags, or shopping posts can be boosted without a shop `[M]`. Shops keep their home page, collections and product pages after the checkout change `[M]`.

**What changed.** Meta's Help Centre states that, as of September 2025, Shops use website checkout: buyers are sent to the seller's own website to complete the purchase. The change affects checkout on Facebook and Instagram, post-purchase management in Commerce Manager (discontinued), the conversion locations and events available for Shops ads, and the ads reporting of checkout metrics on Meta `[M]`. A shop that has not moved must act (for example by setting a checkout URL in Commerce Manager) or the shop can become invisible `[M]`. Some Meta developer pages still describe the earlier model (Meta-processed payment, in-app offer redemption); the Help Centre statement and the developer page describing "all purchases happen on the website checkout" are the later ones `[M]`. Trade press and vendors give 2025-06 as the start, an end-of-August target and 4 September 2025 as the discontinuation date; the exact day is not in Meta's own text (section 3).

**Seller journey under website checkout.** (1) Set up a commerce account (choose Facebook or Instagram, link accounts, shipping options, return policy); (2) manage inventory in a catalog; (3) manage the checkout URL, since all purchases happen on the website checkout `[M]`.

**The checkout URL.** Meta calls an endpoint on the seller's site with a `products` query parameter holding `productId:quantity` pairs separated by commas (RFC 3986 escaped, for example `products=12345%3A3%2C23456%3A1`) and an optional `coupon` parameter. Product IDs must match the Meta catalog; products whose IDs contain a comma or a colon are not supported `[M]`. Validation: submit the URL in the checkout validation tool in Commerce Manager; test in a browser, then with the production URL in the tool, then with the shop in preview mode before making it visible `[M]`. Meta's page requirements: guest checkout, matching content IDs, products, quantities, final price and discounts shown, no second email opt-in, express payment methods, cart cleared on each call, out-of-stock items reported, and coupons applied if valid `[M]`. Tracking: `fbclid` is added to all outbound links; `cart_origin` is `facebook`, `instagram` or `meta_shops`; campaign UTM parameters pass through if the ad had them `[M]`. Multi-country checkout is not supported; for a localised catalog only the main feed is used `[M]`.

**Shops ads.** Ads that send people to the destination Meta predicts is most likely to convert (your website or your shop); API: `destination_type` `WEBSITE`, with a product set ID in `promoted_object` for catalog-based campaigns. They do not support collection format, catalog-based single image or video, or message-a-Page call-to-action buttons; carousel and Advantage+ creative for catalog are supported `[M]`. Delivery to a shop needs targeting in countries listed in the shop's `offsite_iab_checkout_enabled_countries` `[M]`.

Developer pages still list five Shops conversion events (`ADD_TO_WISHLIST`, `ADD_TO_CART`, `INITIATE_CHECKOUT`, `PURCHASE`, `VIEW_CONTENT`), but they describe the model from before the September 2025 move to website checkout; practitioners report that Shops ads now support only `PURCHASE` `[P]`. The "Website and shop" conversion location is likely removed: developer pages still list the `WEBSITE_AND_SHOP` destination type, practitioners report it gone, and it has not been seen in the product `[P]`. No Shops ads Help Centre page was found in the sources read for this knowledge base, and the creation flow has not been seen in an ad account `[M]`, `[P]`.

**Ratings and reviews** are available only for shops in the United States, Taiwan and Korea `[M]`. Commerce eligibility requires policy-compliant accounts, a supported country and accurate information; failure can remove access to Shops and commerce features `[M]`.

**Decision it drives.** Whether a business needs a Shop at all (for Instagram product tags and Shops ads it does) and what its checkout URL must accept.

**Common mistakes.** Treating developer pages describing Meta-processed payment as current; omitting `quantity_to_sell_on_facebook` (the product then cannot be tagged or bought in Shops, see below); a checkout page that needs login or that ignores the `products` parameter; assuming Ads Manager still reports Meta purchases for shop checkouts.

**A warning about dates.** Several pages below describe onsite checkout (purchase completed on Facebook or Instagram), order acknowledgement and cancellation. Section 3.4 records that checkout moved to the seller's site as of September 2025 and that trade press reported Commerce Order Management endpoints blocked at API v26.0. None of the pages below states a date or says which rules still apply after that move; a separate page states that the September 2025 change affects checkout on Facebook and Instagram, management of the post-purchase experience in Commerce Manager (discontinued), the conversion locations and events for Shops ads, and checkout-related ads reporting (no longer applicable) [M] ([source](https://www.facebook.com/business/help/1314349509894768)), but it does not say which of the individual rules below still apply. Read them as the rules of the interface that the developer pages document, and check each against your account before relying on it `[I]`.

**Date of the change.** A Meta developer page states that Shops checkout on Facebook and Instagram ends on 4 September 2025 and that buyers are sent to sellers' own websites `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/concepts/architecture.md)); another developer page says checkout was to end on 4 September 2025 `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/project-guide.md)). No Meta page read states the transaction fee.

**Shops ads conversion event.** A platform page states that the Website and shop location is listed under the Sales objective and supports only the Purchase conversion event and the Click-through attribution setting `[M]` ([source](https://www.facebook.com/business/help/416997652473726)); whether the page reflects the current Ads Manager screen is not known. The developer pages that list five Shops conversion events are described above.

**Quantity to sell.**

**What it is.** [**Quantity to sell**](14-glossary.md#quantity-to-sell) is the number of units of a product that Meta may sell for you. In plain words, it is the stock figure you give Meta. Precisely, it is the `quantity_to_sell_on_facebook` field, a whole number, that replaces the older `inventory` field. The old name is being deprecated and will still be supported in the near term `[M]`.

**Why the system behaves this way.** Meta keeps its own copy of the stock figure (a cache) so it can stop showing a product when it runs out. Every time you send a value, the value you send overwrites the cached one, so your figure is the source of truth `[M]`. Meta also subtracts orders you have not yet acknowledged, so the number it shows buyers is lower than the number you sent while orders wait `[M]`.

**Formula.** Available inventory = inventory you provided − orders not yet acknowledged `[M]`. After you acknowledge an order, you get a 30-minute buffer before the order is removed from the counter, so you can send an updated stock figure `[M]`. Worked example `[I]`: you send 10; two orders of 1 and 2 units wait for acknowledgement. Buyers see 10 − 3 = 7. You acknowledge them and, within 30 minutes, send the new figure from your warehouse (7). If you do not, Meta stops counting them after the buffer and the figure goes back to your last upload, 10, which may be too high.

**Rules for which products need it.**
- `quantity_to_sell_on_facebook` should be added only for products sold through checkout on Marketplace or Instagram Shopping, and matters only for Shops on Facebook and Instagram `[M]`.
- A product without quantity to sell set up cannot be tagged or purchased on Facebook Shop or Instagram Shopping, and does not appear on checkout surfaces. It can still be used in Advantage+ catalog ads without checkout `[M]`.
- Businesses that use onsite checkout should provide it, and must also provide a Google or Facebook product category `[M]`.
- The `availability` and `quantity_to_sell_on_facebook` fields must be filled according to an agreed strategy (for example, which one wins when they disagree); the page does not give the strategy `[M]`. The fields `id`, `title`, `description`, `price`, `quantity_to_sell_on_facebook`, `link` and `image_link` should all be visible in the catalog `[M]`.
- When a buyer cancels, units go back to inventory automatically `[M]`. If a buyer lands on an out-of-stock product, Meta tries to show an in-stock variant, based on variant inventory values `[M]`.

**Limits of the system.** Commerce Platform does not support synchronous inventory management: stock is not updated at the same instant as a purchase, and Meta does not support atomic purchases (purchase and stock decrease as one step). Overselling can therefore happen when the same stock is shared across channels `[M]`. Two protections follow: keep the quantity you give Facebook and Instagram separate from stock used for other channels such as your website `[M]`; and if an order arrives when inventory is 0, the platform should acknowledge it and allow negative inventory so the seller can act, or, if the platform does not support negative inventory, send a `cancel_order` request `[M]`.

**How often to update.** For slow-selling products, a scheduled feed (daily or hourly) with all fields including quantity to sell is the simple approach. For fast-selling products, use the Real-Time Batch API when stock changes or at a fixed interval `[M]`. A partner integration must get inventory and price updates to Meta at least every 15 minutes `[M]`. A scheduled fetch cannot run more often than hourly (2.2.4), so the 15-minute rule can only be met through the Batch API or a platform sync `[I]`. The Catalog Batch API suits catalogs of millions of items with quickly changing stock because one request can create, update and delete many items; recommended for frequent changes such as inventory or price to help prevent overselling `[M]`.

**Which ID to use.** With the Batch API, use your own `retailer_id` as the product identifier. Graph API product updates take the Facebook product ID, while Items Batch API updates take your retailer ID `[M]`. Worked example `[I]`: your SKU is `tee-S-red`, Meta's own ID for the row is a long number; a Graph call to change stock uses the number, a batch call uses `tee-S-red`.

**Partner and platform integration rules.**

- Platform partners (software that connects many sellers to Meta) must upload all of a seller's products to Facebook to help build shops `[M]`.
- Uninstalling the integration (the page calls it MBE and does not expand the abbreviation) disconnects the platform from the seller's account and removes the platform's permission to manage it, but does not change the seller's commerce account details `[M]`.
- Fatal ingestion errors should be monitored and fixed by the integration, because sellers can fix them only to a limited extent `[M]`.
- A catalog is linked to an onsite shop when the `cta` field of `commerce_merchant_settings` equals `ONSITE_CHECKOUT` `[M]`.
- `checkout_config` can be used only by merchants that already have a partner integration; it requires a `checkout_url` pointing to the merchant's checkout page and a `country_code` saying which country the config applies to `[M]`. Section 2.8 above describes a single checkout URL and says multi-country checkout is not supported `[M]`; this rule adds the country condition.
- `native_commerce` marks a product eligible for Direct Checkout when set to Yes, true or 1, ineligible when No, false or 0; if omitted on creation the product is not marked eligible `[M]`.
- For a localised catalog (one catalog with prices for several countries), the main feed must use US as default country and USD as main currency, or checkout fails `[M]`. A localised catalog can restrict Instagram shopping tags to countries that have pricing in the catalog; the catalog used for shopping posts is changed in the Instagram app under Settings, then Shopping `[M]`.
- Sellers must be added to an allow list by a Facebook representative before they can apply for Instagram Shopping with Checkout `[M]`.
- To pass review, the catalog must have products and at least one product with an inventory count above 0 `[M]`.
- Onsite checkout on Facebook or Instagram is unavailable for Pages in unsupported regions (error `PAGE_ADDRESS_NOT_SUPPORTED_FOR_SHOPS_ONSITE`) `[M]`.
- In the old Shops API, the `onsite_commerce_merchant` field is returned only for shops configured for onsite checkout; a shop not configured returns only `id` `[M]`.

**Finding affected products.** Commerce Manager's status filter lists Not eligible, Not approved, Hidden, Hidden in Shops and Not eligible for Shops, so you can find the affected products `[M]`.

**Decision it drives.** Which stock figure you send, how often, and whether your platform partner meets the 15-minute rule.

**Common mistakes.** Sharing one stock count across the website and Meta; not updating after the 30-minute buffer; sending the Facebook ID in a batch call (needs the retailer ID); setting a default country other than US for a localised catalog.

**Commerce platform best practices.** For platforms that connect sellers: a seller moving from another platform must first disconnect there, then redo the click-through flow. The commerce account ID is `merchant_settings_id` from the installation details. No channel ID in `facebook_channel` or `instagram_channel` means that channel is not enabled; Instagram Shopping status must be `APPROVED`. The catalog ID can be fetched from the Page ID or CMS ID; the Commerce Merchant Settings API needs the CMS ID, got by a GET to `fbe_business/fbe_installs` with the external business ID. A commerce account is backed by one Facebook Page owned by the same business and can connect several Instagram accounts `[M]`.

Cadence: a scheduled feed syncs every 15 minutes; read orders every 5 minutes and acknowledge them; Facebook cancels an order automatically if the seller misses the service-level agreement shipping time, and a cancelled order cannot be shipped. Upgrading offsite to onsite: begin listening when the Shop is set up. Downgrading: keep pulling orders 1 hour and handle fulfil, cancel or refund for 30 days. Deleting a Shop: stop listening 60 minutes later `[M]`. The privacy-policy locale uses BCP 47 (for example `en`); `korea_ftc_listing` is optional `[M]`. Partners must let sellers enter Pixel information, pass diagnostics to the seller, and add the Conversions API alongside the Pixel `[M]`.

**Test accounts, eligibility and review status.** Test commerce accounts: US sellers only, cannot become regular accounts, limited number per Business Manager, no Instagram channel yet, test shop visible only to Page admins `[M]`. Page eligibility returns `reasons` only if ineligible, such as `PAGE_ALREADY_ASSOCIATED_WITH_ONBOARDED_CMS`, `VIEWER_IS_NOT_PAGE_ADMIN`, `VIEWER_IS_NOT_BUSINESS_ADMIN` and `PAGE_ADDRESS_NOT_SUPPORTED_FOR_SHOPS`. Troubleshooting checks: `cta` shows onsite or offsite; `shop_setup` must be in SETUP; missing payment is shown by `payment_setup`; a Shop is hidden unless `review_status` is `APPROVED`; `IN_REVIEW` hides it for up to 28 days. Rejected sellers must delete the CMS and set up again with different credentials such as a bank account. The only documented `review_status_reason` value is `UNKNOWN`; Instagram Shopping approval is not returned by the API `[M]`.

Marketplace: the seller must be on an allow list set by a Facebook representative, then click Activate Marketplace; Facebook Ops reviews. Programmatically set `marketplace_approval_requested` true; the request passes through several statuses, after which Meta checks seller policy compliance `[M]`.

**Further Shops onboarding and deprecation notes.**

- **Instagram Shopping onboarding.** A seller that has no eligible Instagram account before starting Meta's merchant onboarding (MBE) cannot onboard into Instagram Shopping, but can add the channel later in the MBE management view. The Instagram account must be approved for Shopping, otherwise there is no Instagram distribution and no commerce orders `[M]`.
- **The commerce architecture page is itself marked deprecated.** It states that checkout on Facebook and Instagram ends on 4 September 2025 and that buyers go to sellers' own websites `[M]`. Developer pages may carry such a deprecation notice.

Sources: F335–F342, F135, F343; F344–F354, F120, F355–F363; F364–F370; F1056–F1059, F1061–F1072, F1074, F1077–F1079, F1081–F1096, F1098–F1105, F1111, F1112, F1149, F1197–F1199; F1218–F1221, F1265–F1276, F1297, F1298, F1378–F1384, F1394, F1395, F1405–F1411, F1425–F1442; F630, F644, F652, F658

### 2.9 Collaborative ads

**What it is.** A brand runs performance campaigns using product catalogs shared by retail partners, to drive sales on the retailer's website or app `[M]`.

**Mechanism.** The retailer shares part of its catalog (a catalog segment, a part of a catalog or a superset of product sets) with the brand. The brand runs Advantage+ catalog ads with Awareness, Traffic or Sales objectives against that segment and gets standard reports plus product-level and retailer-level reporting. Changes the retailer makes to its main catalog update the segment automatically (the second half is `[A]`). In the API the brand's campaign uses a `catalog_segment_ID` in place of a catalog ID and a separate ad account per retailer `[M]`.

**Whose pixel.** The conversion Pixel belongs to the retailer. The brand sees aggregated conversion metrics in Ads Manager and product-level reporting in Collaboration Centre, and cannot access the retailer's Events Manager, raw events or debugging `[M]`. The message "Event information is unavailable because this catalogue segment is shared from another business's catalogue" is expected and not an error `[M]`.

**Partner event requirements.** ViewContent needs `content_ids` and `content_type`; AddToCart and Purchase need `content_ids`, `content_type`, `contents` (with quantity), `value` and `currency`; `content_type` must be `product`. If these are missing the error "Catalogue is not CPAS compliant" appears; the brand cannot fix it, the partner must change its tracking `[M]`. Meta says match rate should be 95% or higher for collaborative ads; causes of a low rate include group IDs sent instead of variant IDs `[M]`.

**Audiences.** Brands can retarget people who interacted with products on the retailer's site or app, or use broad audiences; awareness audiences can be reused in sales campaigns `[M]`. Retailer custom audiences (premium option; includes category-level retargeting, previously called "extended audience retargeting") let retailers share audiences with domain protection: the brand's campaign sends traffic only to the retailer's site. Brands cannot download or reshare the audiences, see customer information or build lookalikes from them `[M]`. Whether "Extended Audience Retargeting" in the API and "Retailer custom audiences" are separate products or one renamed is not settled in the sources read.

**Reporting.** "Purchases with shared items" counts purchase events with at least one shared item; Collaboration Centre's "Quantity purchased" counts items; a multi-item purchase sent in one Pixel event shows one purchase and several quantity. Product-level reporting counts every conversion in the segment, including items outside the ad's product set. Some Ads Manager metrics are blank, and demographic and placement breakdowns are not available `[M]`.

**Managed Partner Ads** is a marketplace programme in the API: sellers are checked for eligibility on average purchase value and number of purchases in the past 28 days, then onboarded through a Seller Business Creation API that creates a child Business Manager, Page, ad account and catalog segment; the marketplace sets maximum spend limits for prospecting and retargeting ad sets as a percentage of budget `[M]`.

**Decision it drives.** Whether a brand with no website store can advertise through retailers; what the partner must fix when the compliance error appears.

**Common mistakes.** Treating the compliance error as the brand's to fix; sending group IDs from the partner's tracking; expecting event-level data from the retailer's Pixel.

Further sources agree with the points above: shared catalog segments, Awareness, Traffic or Sales objectives, the retailer's Pixel, the brand's aggregated view with no access to the retailer's Events Manager, the expected "event information unavailable" message, and a 95% match-rate target `[M]`.

**Another cause of a low match rate.** Besides group IDs sent instead of variant IDs, a low rate can be caused by events sent for products that are not in the shared catalog segment `[M]`. Worked example `[I]`: the retailer's site sends 1,000 Purchase events; 150 are for products the retailer did not put in the segment shared with you. Even with perfect IDs, at most 850 of 1,000 match, a rate of 85%, below the 95% target. The fix is a wider segment or event filtering by the retailer, not a feed change on your side.

**IDs.** In the retailer's tracking, `content_type` must be `product` `[M]`; this is covered above.

Offline conversion reporting depends on the retail partner's setup. To investigate, give the partner the campaign ID, date range and expected versus actual conversions, and ask them to confirm events fire. The partner must send specific parameters: AddToCart needs `content_ids`, `content_type`, `contents` with quantity, `value` and `currency`; Purchase and AddToCart need quantity in `contents`. The advertiser cannot fix this; the partner must change its tracking. Low match rates can come from integrations sending group IDs instead of variant IDs `[M]`.

**Partner Premium Options.** A platform page states that Extended Audience Retargeting and Retailer custom audiences are separate Partner Premium Options (retailer add-ons), each with its own field in the API update call `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/collaborative-ads/partner-premium-options.md)).

Sources: F371–F377, F165, F378–F384; F385–F396; F397–F401 (AI answer); F1116–F1122, F1194; F1620–F1627

### 2.10 Promotions and offers

**What it is.** A feature that shows active promotions on eligible ads; where auto-apply is available the promo code is applied at checkout in the in-app browser, otherwise the shopper sees the code highlighted and can copy it `[M]`. Promotions can come from Shopify, the website, other ads, or offers created in Commerce Manager or Ads Manager.

**Mechanics.**
- Sourcing: automatic (Meta collects promotions from ad creative, existing ad inventory, the website and synced offers, and favours the one most likely to drive engagement) or manual (pick surfaced promotions or "Add promotion" with code, amount, optional maximum discount, condition and dates) `[M]`.
- Crawled promotions are switched on or off with the "Detected offers" setting in Commerce Manager; it does not apply to Shopify-synced offers, which must be unsynced in Shopify. A promotion cannot be turned off for a single ad; you change or add the promotion on that ad. Settings apply when an ad is created, duplicated or edited `[M]`.
- Prerequisites: a Pixel with active events, a Sales campaign, conversion location Website or Website and app, goal "Maximise number of conversions" or "Maximise value of conversions"; at ad level set Browser add-ons to None `[M]`.
- Highlighting: promotions may be highlighted before the click; on Instagram Stories the call to action changes to "See offer" `[M]`.
- Offers in Commerce Manager (Offers, Manage offers, Create manually; needs Manage catalog permission): amount off items, free delivery, Buy X get Y, free gift; promo codes are Automatic (no code, auto-applied) or Public (code shown to anyone visiting the shop). An offer applies to the whole catalog by default; "Select specific products" creates a product set; "don't include products that have a sale price" excludes marked-down items `[M]`.
- Offers API: an offer feed (`feed_type` `OFFER`) with required `offer_id`, `application_type` (`SALE`, `AUTOMATIC_AT_CHECKOUT`, `BUYER_APPLIED`), `start_date_time`, `value_type` (`FIXED_AMOUNT` or `PERCENTAGE`, percent 0 to 100) and `target_granularity`; up to 100 coupon codes per offer (buyer-applied only) and 3 offer tiers; a lower `application_priority` is evaluated first `[M]`.
- Separately, sellers can sync `live_special_price` (a live-only special price; two extra digits for cents, so 599 means 5.99) from API v23.0 onward (changelog entry of 2 September 2025) `[M]`.

Meta's own claim that promo codes lift conversion rate (4.6% for small and medium businesses) has no published method and is listed in section 3. No Meta page on the older "offer ads" was found in the sources read for this knowledge base.

**Common mistakes.** Expecting to switch a promotion off for one ad; leaving Browser add-ons on; a crawled promotion on the website appearing on ads you did not intend `[I]`.

**The offers integration.**

**What it is.** The [**offers integration**](14-glossary.md#offers-integration) is the way a platform partner (a store-building software company) sends sellers' discounts to Meta so they show on Meta's shopping surfaces. Which method applies depends on who holds the master list of offers `[M]`:
- If the partner is **not** the source of truth, it must show sellers a Commerce Manager redirect link to sync standard offers to Meta `[M]`.
- If the partner **is** the source of truth, it must use the Offers API to set up recurring syncs of seller offers `[M]`. This is currently a gated capability: interested partners must contact their Meta representative `[M]`.
- Meta recommends against using Commerce Manager offer creation as a long-term way to keep offers in sync, and says partners should prioritise the offer types most sellers use `[M]`.

**Types of offer.** Besides Meta-funded offers, supported seller-funded offers are: allocated to individual items, allocated across items, free shipping, and Buy X Get Y `[M]`. Promotion offers can apply to the whole shop, to specific collections, or to selected products, and can require a minimum spend or a quantity or use tiers `[M]`. Order-level offers (a discount on the whole basket) and Buy X Get Y are gated and must be requested explicitly, after order-processing workflows support them `[M]`.

**Visibility.** An offer with `application_type` `SALE` or `AUTOMATIC_AT_CHECKOUT` is visible to all buyers and shown automatically. An offer with a coupon code should use `BUYER_APPLIED`; by default these are not displayed on shopping surfaces `[M]`. A secret code offer must be typed in manually at checkout `[M]`. The feed type for the generic feed files API is listed there as `PROMOTIONS` (see section 2.12); the Offers API feed type is named `OFFER` earlier in this section. The pages do not say whether these are the same feed under two names `[I]`.

**How a discount is calculated and recorded.**

- **Item-level offers:** total discount on a line item = quantity × per-item discount `[M]`. Worked example (Meta's): 5 USD per item on 3 units gives an `applied_amount` of 15 USD `[M]`. With 4 units the amount is 20 USD `[I]`.
- **Order-level offers** are spread across line items and units, not applied to one unit; at fulfilment and at cancellation the amount on a line item is split into sub-allocations `[M]`. The pages do not give the spreading method.
- Item-level offers are not currently recorded as explicit allocations `[M]`.
- **Refunds** accept a refund amount input only for orders with order-level offers; quantity-based refund inputs are not supported `[M]`. A refund amount entered on an order is passed through as the pre-tax refund and is not changed by order-level discounts `[M]`.
- **Promotion details on an order** are static: they show the offers applied when the order was created `[M]`.
- **Who pays.** At fulfilment, Meta pays the seller separately for the discount value of a Meta-funded offer `[M]`.

**Identifier changes.** Once the Buy X Get Y capability is added, sending the `retailer_id` parameter makes the request fail; the field should no longer be provided in order-management calls. Calls for line items with Buy X Get Y offers must pass `item_id` instead `[M]`. Applied discount allocations still link back to the seller's original offer through `retailer_id` `[M]`.

**Decision it drives.** Whether you must use the Offers API or the redirect link, and whether your order system can split order-level discounts.

**Common mistakes.** Using `BUYER_APPLIED` and expecting the offer to show automatically; sending `retailer_id` in order calls after enabling Buy X Get Y; keeping Commerce Manager creation as the permanent sync method.

An [**offers integration**](14-glossary.md#offers-integration) is the work a platform does so offer discounts flow correctly through orders. Integrators must process fulfilment, cancellation and refunds for every Meta-supported offer type `[M]`. `amount_available_for_refund` on a line item shows what is still refundable, allowing for order-level discounts. Formula: price per unit x quantity fulfilled, minus fulfilled order-level promotions, minus total already refunded for that line. A Meta-funded offer does not reduce tax. For refunds on Meta-funded items, the refund splits between buyer and Meta in the same proportion paid at fulfilment `[M]`.

Worked example `[I]`: unit price 40.00 USD, 3 fulfilled, order-level promotion share 12.00 USD, 20.00 USD already refunded: 40 x 3 = 120; 120 - 12 = 108; 108 - 20 = 88.00 USD refundable. If Meta funded 25% of the discount, Meta's share of a refund follows the same proportion as at fulfilment.

Manual sync: POST to the uploads edge of the offer feed. Setting `public_coupon_code` opts a code into visible merchandising on Meta. Order-level allocations are recorded on cancellation objects for cancellations and on payment objects for fulfilments `[M]`.

Sources: F402–F409, F245, F410–F413; F414–F419; F420, F421; F1060, F1097, F1113–F1115, F1123, F1124, F1126–F1144, F1200; F1385–F1393

### 2.11 Travel, automotive and real estate catalog ads: overview

These verticals use the same machinery with different item types, events and fields. The overview, the automotive setup rules and the hotel migration steps are documented in the sources read; field specifications for travel (flights, destinations) and real estate were not found, and the automotive pages do not list the required vehicle fields.

| Vertical | Item type and catalog | Events | Notes |
|---|---|---|---|
| Travel (hotels, flights, destinations) | `HOTEL`, `HOTEL_ROOM`, `FLIGHT`, `DESTINATION`; catalog type Travel `[M]` | Search, ViewContent, InitiateCheckout, Purchase, with vertical-specific parameters; app SDK equivalents `fb_mobile_search`, `fb_mobile_content_view`, `fb_mobile_initiated_checkout`, `fb_mobile_purchase` `[M]` | Retargeting matches visitors to the properties, flights or destinations they viewed; prospecting reaches travellers at any planning stage; the same catalog serves both; "Define a broad audience" at ad-set level; location targeting means where people are now, not the destination. Meta's advice for a new campaign: optimise for clicks first with auto-bid, then after 3 to 4 days switch to purchases or InitiateCheckout `[M]` |
| Automotive | `VEHICLE`, `VEHICLE_OFFER`; catalog type Auto or Automotive (the naming differs between Meta pages) `[M]` | Pixel or SDK connected to the vehicle catalog | One feed or one per vehicle group; product sets group vehicles; an on-Facebook destination exists in the API `[M]` |
| Real estate | `HOME_LISTING`; Property catalog `[M]` | Cross-device intent signals | Partial-upload option updates only changed items; campaigns marketing housing must set the special ad category `HOUSING`, which restricts targeting `[M]` |

The Pixel can fill a product catalog but not a travel or automotive catalog; for those use a feed or the Batch API `[M]`. Manual product sets are not available for these types; use filters `[M]`.

**Hotel catalog migration.** Meta's partner guide gives a schedule: enhanced hotel catalog infrastructure on 9 July 2026 (new hotel catalogs created on it), asset cloning and ID mapping on 10 August 2026, and a legacy deprecation deadline of 10 February 2027 after which legacy catalog management is blocked. Legacy catalogs, sets and feeds are cloned with new IDs; existing ads keep legacy IDs until they expire; Ads Manager can show duplicate reporting for about 90 days after cutover. Whether the first two milestones happened is not confirmed by any later page `[M]`.

**Legacy Advantage+ shopping campaigns.** The staged retirement of the legacy types is described in [03-campaign-structure](03-campaign-structure.md); the catalog-specific points are these. At API v26.0 (29 July 2026) all edits and migration of the remaining legacy campaigns are blocked, and those still using the existing-customer budget cap are paused `[M]`. Legacy campaigns with more than 50 ads per ad set cannot be migrated at all `[M]`.

**Hotel catalog migration.** The schedule is 9 July 2026, 10 August 2026 and 10 February 2027 (above); it is not confirmed that the first two milestones happened. The migration guide adds the following `[M]`:
- It applies only to people who manage hotel catalogs through the API.
- From 9 July 2026 all new hotel catalogs are created on the enhanced catalog infrastructure, and legacy hotel catalog creation is blocked once that infrastructure is enabled on that date. All migrations must be complete by 10 February 2027, after which legacy catalog management is blocked. The guide states both dates as facts; no later page confirms that they were carried out as scheduled.
- **What you must check.** Creative templates must be validated against the new catalog; field references such as `hotel.name` stay the same. Pixel and Conversions API event names and parameters for hotel events do not change.
- **How to start.** The Developers portal shows an "Action required" card titled "Migrate your hotel catalogs to new asset IDs" when eligible hotel catalogs exist. "Download mappings" produces a CSV named `hotel_asset_id_mapping.csv` for the selected catalogs; it lists how old IDs map to new ones `[I]`.

**Decision it drives.** If you manage hotel catalogs in the API, download the mapping, validate templates and move before 10 February 2027.

**Hotel catalog migration: what to do.** The partner guide adds the steps and the rules that decide whether your ads and reports keep working `[M]`.

**Who must act.** A catalog managed only in Commerce Manager needs no action, because Meta migrates it automatically `[M]`. Anyone who manages hotel catalogs through the API or a feed must update their calls `[M]`.

**What does not change.** Feed uploads stay CSV, TSV or XML; feed field names do not change; dynamic product-set filters keep the same syntax; product-set filter rules and product counts carry over to the new catalog `[M]`. Existing ads keep running during migration and resolve items through the mapped new catalogs `[M]`.

**What does change.**
1. **Get the mappings.** In the migration dialog, tick each hotel catalog whose mappings you want and select Download mappings `[M]`. Businesses that use the API receive the asset ID mappings as one CSV file with the columns `legacy_asset_id`, `new_asset_id`, `asset_type`, `legacy_catalog_id` and `business_id` `[M]`. Product sets are recreated in the new catalog and their mappings arrive with the catalog mappings `[M]`.
2. **Point your code at the new IDs.** All Catalog Management API calls must reference the new asset IDs; feed URL endpoints must reference the new catalog ID `[M]`.
3. **Point new ads at the new catalog.** When you create or update ads, set the campaign `promoted_object.product_catalog_id` to the new catalog ID and the ad set `product_set_id` to a product set inside the new catalog `[M]`. New ads must use the new catalog and product set IDs; existing ads keep their legacy IDs until they expire `[M]`. Meta recommends creating new ads against the new catalog after cutover for best performance `[M]`.
4. **Expect two catalogs for a while.** During the double-write period Meta automatically copies changes from the legacy catalog to the new one `[M]`. After the transition period only new catalog data is active `[M]`. New reporting data accrues on the new catalogs `[M]`.

**Reporting.** To separate legacy from new results, add the `product_catalog_id` filter to insights requests. To see one combined figure, Meta recommends tracking performance by retailer or advertiser ID, which combines both catalogs `[M]`.

Worked example `[I]`: an advertiser has legacy catalog A (spend USD 4,000 in the month) and, after cloning, new catalog B (USD 1,000). Filtering by `product_catalog_id` shows USD 4,000 and USD 1,000 separately; grouping by advertiser ID shows USD 5,000, which is the figure to compare with the previous month.

**Automotive ads.**

**Prerequisites.** A Facebook Page and an ad account; a catalog, a product set and vehicle events set up before you follow the guide `[M]`. Updating a catalog requires the `business_management` permission `[M]`.

**Campaign settings.** The campaign objective must be `PRODUCT_CATALOG_SALES` (the API's name for the catalog sales objective; the Ads Manager wording is "Sales") `[M]`. To send inventory ads to an on-Facebook destination, set `destination_type=FACEBOOK` in the ad set `[M]`. Automotive ads do not accept inline dynamic audience targeting in the ad set; create the audience first `[M]`. An ad can show one product or a carousel of several `[M]`.

**The catalog.** Create an automotive (Vehicles) catalog in Commerce Manager using a supported format and the fields for your use case; each advertised vehicle needs all required fields `[M]`. You can use one feed for all vehicles or several, each covering one dealership or region `[M]`. To debug a feed, choose Vehicles in the catalog drop-down of the Product Feed Debug Tool `[M]`. The overview table lists "one feed or one per vehicle group"; dealership and region are examples.

**Pixel and the catalog.** A pixel is associated with the catalog in Meta Business Suite, Product Catalogs, Settings, Associate Sources `[M]`; another page gives the path Business Settings, Data Source and Catalogs, select the catalog, Associate Sources, to link the pixel and app `[M]`.

**Automotive model ads.** These need only one product feed; follow Meta's recommended feed guidelines `[M]`. Correct Pixel setup matters because the machine learning relies on pixel visitor-to-product interaction data `[M]`.

**Automotive offer ads and events.** A vehicle models and offers catalog holds information about offers, vehicles and the markets where each offer is valid `[M]`. Only four standard pixel events are available for offer ads: ViewContent, Search, AddToWishlist and Lead; place Search on offer search and search-result pages `[M]`. After the feed uploads, you may create product sets to filter offers further; the `content_ids` values must match `vehicle_offer_id` values in the offers feed `[M]`.

**Other verticals.** If your catalog is for travel, automotive, streaming media, professional services or other verticals, edit the relevant fields for those products instead of the retail fields `[M]`.

**Common mistakes.** Sending retail fields to a vehicle catalog; sending `content_ids` that are not offer IDs; expecting the Purchase event in offer ads.

The vehicle catalog is named in `promoted_object` at campaign level; the ad set holds bidding and targeting. If `destination_type` is not set, the destination is the catalog's website URL `[M]`. Meta creates one vehicle set with all vehicles automatically. Product-set filters support ten operators (`i_contains`, `i_not_contains`, `contains`, `not_contains`, `eq`, `neq`, `lt`, `lte`, `gt`, `gte`); `lt`, `lte`, `gt`, `gte` work only on numeric fields `[M]`. The audience ID from a custom audience call goes in `dynamic_audience_ids` at ad-set level.

**Template tags** in double curly brackets are replaced with vehicle values when the ad is displayed, in text and URL; values are visible to people who click. Tags map to vehicle fields: BODY_STYLE, CITY, CUSTOM_LABEL_0 to 2, DEALER_ID, DEALER_NAME, DESCRIPTION, DRIVETRAIN, EXTERIOR_COLOR, MAKE, MILEAGE, MODEL, PRICE, REGION, SALE_PRICE, STOCK_NUMBER, TITLE, TRIM, URL, VEHICLE_ID, VIN and YEAR. All required vehicle details must be sent through vehicle events first. `template_url_spec` sets the click-through URL; if missing, the catalog URL is used. Static cards can mix with dynamic cards. Creating the ad needs ad set ID and creative ID `[M]`.

**Pixel events for automotive offers.** Fire ViewContent for vehicle or offer pages, AddToWishlist when a visitor saves or likes an offer, Lead for hard leads. `content_type` is required and must be `vehicle_offer`; `content_ids` is required for ViewContent, AddToWishlist and Lead, recommended for Search. Allowed values: `year` is the launch year (yyyy); `body_style` CONVERTIBLE, COUPE, HATCHBACK, MINIVAN, TRUCK, SUV, SEDAN, VAN, WAGON, CROSSOVER or OTHER; `transmission` AUTOMATIC, MANUAL, OTHER or NONE; `fuel_type` DIESEL, ELECTRIC, FLEX, GASOLINE, HYBRID, PETROL, PLUGIN_HYBRID, OTHER or NONE; `drivetrain` 4X2, 4X4, AWD, FWD, RWD, OTHER or NONE; `price` as cost, a space, ISO code; `preferred_price_range` a min and max array with up to 2 decimals. Place the pixel on every relevant page, not only the optimised ones `[M]`.

Sources: F5, F7, F52, F422–F441, F246–F248, F442–F450; F451–F459; F12, F460–F464; F465–F467; F1146–F1148, F1151–F1159, F1161–F1179, F1208; F1520–F1571; F634–F643, F675, F745–F747, F749–F754, F932

### 2.12 Ratings, reviews and content feeds

**Generic feed types.** The generic feed files API accepts a required `feed_type` that must be one of `PROMOTIONS`, `PRODUCT_RATINGS_AND_REVIEWS`, `SHIPPING_PROFILES` or `NAVIGATION_MENU` `[M]`. Ratings and reviews currently work only in the United States, Taiwan and Korea, and the country that counts is the one chosen when the Meta shop was created `[M]`.
- **Shipping profiles.** `shipping_profile_id` is required and should be generated deterministically by the platform, equal to the product's retailer ID `[M]`.
- **SKUs.** Send the product item's retailer ID in the SKUs field, because SKU matching is planned and will be more accurate `[M]`.
- **`retailerID`** is optional and must match the item's ID field in the product feed `[M]`.

**The review feed.**

**What it is.** A [**review feed**](14-glossary.md#review-feed) is a file in which a platform or seller sends customer product reviews to Meta so they can show on the shop. In plain words, it is your product reviews as data. Precisely, it is sent as JSON with the fields described in the schema; a CSV schema also exists `[M]`.
- `content` (review text) is required, must be a non-empty string, and emojis must be UTF-8 encoded `[M]`.
- `store.name` is required and holds the name of the store the review feed is for `[M]`.
- `incentivized` is a required true/false field saying whether the review came from a merchant's incentivised promotion (for example, a discount in exchange for a review) `[M]`.
- Worked example `[I]`: a review of "Great fit 👍" is valid if encoded as UTF-8; an empty string is rejected; a row without `incentivized` is incomplete.

**Decision it drives.** Whether your review app exports the flag for incentivised reviews, which a plain export may not carry `[I]`.

**More rules for the review feed** `[M]`: rating is a required integer 1 to 5; `createdAt` (CSV `created_at`) is required in ISO 8601; each `secondaryRatings` value is an integer 1 to 5 (5 best); merchant reply content is a required non-empty string with UTF-8 emojis; product `url` (and each variant's `url`) is a required link to a detail page on the store's own site. If `reviewer.reviewerID` or `reviewer.isAnonymous` is given, `reviewer.name` becomes required. `country` must be ISO 3166 alpha-2; `merchant_response.language` ISO 639-1. `storeUrls` lists only domains the store owns, never third-party seller sites such as amazon.com. Products sharing reviews are linked by a `groupID` or by listing variants in `variants`. Reviews are ingested only if the shop was visible in the past two days.

**Articles, publications, apps, media titles and other verticals.**

- New catalog vertical values include `media_titles`, `apps_and_software`, `articles_and_publications`, `services` and `activities`; the list on the page is partial `[M]`.
- **Articles and publications.** Needs the `catalog_management` permission on the app. Items can be created by product feed, the Items Batch API or the catalog edge. A product-set edge lists ebooks, audiobooks, magazines, newspapers and other written items `[M]`. In product-set filters, `publication_category` accepts only Article, Ebook, Audiobook, Blogpost, Book, Magazine, Newspaper, Report, Whitepaper, Journal, Newsletter or Other, and `date_published` must be written YYYY-MM-DD `[M]`.
- **Media titles.** The `release_date` filter must be YYYY-MM-DD, and Product Set Media Titles cannot be created on the product-set-edge node; use the Product Set node `[M]`. On update, `price` and `sale_price` are integers in the smallest currency unit, such as cents `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/reference/media-titles.md)). The type of `tags`, and whether the string form of `price` applies to other calls, is not known.
- **Apps and software.** An item requires `retailer_id`, `name`, `description`, `image_url` and `url`; every other field is optional `[M]`.
- **Supplementary feeds.** Content IDs must match exactly between the supplementary feed and its linked main feed `[M]`. Such a feed only updates existing items (2.2.4).

Sources: F1008, F1013, F1107–F1110, F1145, F1180–F1192; F1231, F1412–F1424

### 2.13 Value optimisation for profit in catalogs

**What it is.** [**Value optimisation for profit**](14-glossary.md#value-optimisation-for-profit) means telling Meta how much profit each product makes so that delivery aims at profit, not at revenue. In plain words, it steers ads to buyers who choose your high-margin items. Precisely, you set a profit value per product in the catalog feed, and Meta sums the profit of the products in each purchase `[M]`. Ordinary value optimisation (module 04: [Bidding and budget](04-bidding-budget.md), section 2.3) uses the purchase value the Pixel sends; this variant replaces that value with catalog profit.

**Requirements.**
- The method requires Advantage+ catalog ads at the ad level `[M]`.
- Meta recommends a catalog match rate above 90 percent. If the rate is lower, some purchases resolve to no catalog item and their profit is not counted `[M]`. Section 2.4 defines the match rate (matched events ÷ total events).
- Where purchases have several units of a product, use `contents` (item IDs with quantity) instead of `content_ids` `[M]`.
- Do not send `net_revenue` with these events, because a `net_revenue` value overrides the catalog profit values `[M]`.

**The field.** `estimated_margin` is a number followed by a three-letter ISO 4217 currency code, for example `12.00 USD`. It need not be a real money value: an obfuscated or indexed value is allowed if relative profit between products is preserved `[M]`. Worked example `[I]`: product A earns 12.00 USD and B earns 5.00 USD. A purchase of two A and one B has profit 2 × 12 + 5 = 29 USD. Sending 60 and 25 (index) keeps the 12 : 5 ratio and gives the same relative profit.

**What a low match rate does.** Suppose a purchase has three items and one item's ID does not match the catalog. Meta counts the two matched items only `[I]`; if the unmatched one was the high-margin item, profit is understated for that order.

**Pixel and catalog link.** Link the pixel and app to the catalog in Business Settings, Data Source and Catalogs: select the catalog and click Associate Sources `[M]`.

**Decision it drives.** Whether you can maintain a trustworthy margin per product, and whether your match rate is above 90 percent before turning it on.

**Common mistakes.** Sending `net_revenue` as well; using `content_ids` with multi-unit orders; sending margin without a currency code.

**Field rules.** Use a period as the decimal point in `estimated_margin`; it can be negative for loss-making products. Purchase events must include `content_ids` or `contents` matching catalog IDs. Meta multiplies each product's margin by the quantity in `contents` `[M]`.

Worked example `[I]`: a purchase of 3 units of a product with `estimated_margin` 6.50 USD gives 3 x 6.50 = 19.50 USD margin for that line; a loss-maker at -2.00 USD, 2 units, contributes -4.00 USD.

Sources: F1193, F1201–F1208; F1443–F1446

## 3. Practitioner evidence

Every row below is from a named practitioner, agency, vendor or trade-press source; "vendor" means the source sells a tool or service. None of it is controlled, independent evidence about catalog ads, and no study read for this knowledge base compares Advantage+ catalog ads with manual product ads or prospecting with retargeting under controlled conditions. Meta's own catalog-ad claims are in 3.6 for comparison.

### 3.1 Matching and feed quality

The evidence amounts to a pattern: the most reported problem is a content ID that differs between the website events and the catalog, and it is most often reported on Shopify-managed catalogs. All of it is merchant or vendor report, not tested.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Shopify merchants, 2023–2024 threads `[S]` | Parent product ID sent as `content_ids` with `content_type` `product_group`, while the catalog's content ID is the variant ID; match rate card read 0% | Single merchant reports; one reply claims group-level matching works while the variant-level card shows 0% | Agrees that a mismatch of ID level breaks the card; whether product-group events count toward the variant-level card is not documented |
| Shopify merchants, 2023–2024 `[S]` | Shopify support called parent-ID events expected; Meta support reportedly said the Content ID setting is locked for Shopify-managed catalogs and alignment must happen on Shopify's side; neither resolved the case | Merchant-reported | Adds: no Meta page states the expectation |
| Wetracked, vendor `[P]` | When Pixel content IDs differ from catalog content IDs, ViewContent, AddToCart and Purchase cannot be linked to products; for catalogs synced via Facebook or Instagram Meta expects the variant ID; the warning clears within a few days after the fix | Vendor; needs official check | Agrees with the exact-match rule; the "expects variant ID" and timing claims appear on no Meta page found in the sources read |
| Agency catalog health targets (a 2026 practitioner list) `[P]` | Check weekly: product approval 98%+, image quality 85%+ rated high, attribute completeness 90%+, inventory sync within 30 minutes | Agency targets; no method | Not Meta thresholds; Meta publishes none |
| Merchant reports, 2024 `[S]` | Match-rate page showed 100% while "Product adds to cart" and "Product purchases" were marked MISSING, with no Pixel Helper errors | One thread; a reply recommended reinstalling the app and setting up the Conversions API through Google Tag Manager | Adds: the card and the per-event status can disagree |

**A pre-launch quality threshold for value optimisation for profit.** One practitioner gives a quality threshold that Meta does not publish.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib (practitioner article) | Event Match Quality (EMQ, Meta's 0–10 score of how well event data matches people) above 7.0 before launch; the same article also cites 6.0 | Practitioner advice; no method; EMQ is a different measure from the catalog match rate | Meta sets no pre-launch EMQ threshold; it says higher match quality gives better results. Meta's only stated threshold here is catalog match rate above 90 percent |

Sources: F468–F471; F472–F486; F1203

### 3.2 Product sets, structure and audiences

The vendors disagree on how to split budget between prospecting and retargeting and on how much product volume is enough; their figures are rules of thumb. They do agree, loosely, that retargeting needs enough purchases to learn.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| TGM, agency | A product set needs about 50 purchases a week to exit learning; at USD 33.80 per purchase that is about USD 240 a day per set; below that, run one broad set | Vendor; attributed to Meta by the vendor and not checked; the USD 33.80 is the vendor's median | Agrees with the general 50-in-7-days rule; the per-set application is the vendor's `[I]`: 50 × 33.80 ÷ 7 ≈ USD 241 |
| TGM, agency | Break-even ROAS = 1 ÷ gross margin (30% margin: 3.3x); tag products in four margin bands in `custom_label_0` and build sets from them | Vendor method | Uses the custom-label mechanism in 2.5 |
| TGM, agency | Exclude purchasers from catalog retargeting for 7 days (apparel) or about 25 days (30-day consumable); exclude products with fewer than 5 units in stock from prospecting sets | Vendor; no data | Differs from Meta's 10-day example; Meta's figure is a recommendation, not a rule |
| Marpipe, vendor, 10 June 2026 | Under about 50 purchases a week, stay on manual retargeting with warm audiences; above that put 20–30% of the catalog budget into broad prospecting; broad set: Sales, age and gender open, no interest or lookalike layers | Vendor; no test data | Consistent with Meta's "avoid too many criteria"; the split is opinion |
| ATTN, agency, 23 March 2026 | Prospecting about 60% of budget, retargeting about 40%; another post splits 40–50% high-intent retargeting, 30–40% mid, 10–20% interest prospecting | Agency rules of thumb; no evidence | Not in Meta's guidance; the two splits differ |
| Creators (YouTube summaries) `[S]` | Keep at least 12–15 products per set; 100+ products for best results | Opinion | Meta says only to use large sets; minimum 2 for carousel and 4 for collection |

Sources: F487–F493; F494, F495.

### 3.3 Catalog creative

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Smartly, vendor, 30 September 2025 | A retailer's US conversion lift study: adding catalog product video (AI video from existing images) to usual static catalog ads gave +65% incremental purchases, -39% cost per incremental purchase, 6.5x incremental ROAS | Vendor case study; one advertiser | Adds a lift-based data point on product video; Meta publishes no test design |
| Smartly, vendor, 1 October 2024 | A MENA beauty retailer: catalog product video versus business as usual: +41% purchases, +12% ROAS, -29% CPA | Vendor; method not described | Same |
| AdExchanger, 12 March 2024 | One Swiss sneaker brand reported 41% higher ROAS and 45% lower cost per purchase from video (quoted via a Meta executive) | Single brand | Same |
| Mergado with Effectix, vendor, 2026 | Two identical ad sets, same budget and copy, only product images differed (edited with an image tool versus originals): edited-image set had 70.88% lower cost per checkout and 27.23% lower cost per 1,000 people reached (significant at alpha 0.1); no win on cost per click | One store; 5 days; 7-day click plus 1-day view; small sample | Adds a controlled A/B on feed images, from the vendor that sells the tool |
| Agency post, 26 November 2025 | Campaigns that gained 40%+ started with 8–12 distinct creative concepts; one brand moved from 5 background variants (about 11% gain) to 15 concepts (about 47% lower cost per acquisition) | Single post; limited method | Related to [06-creative](06-creative.md) |
| TGM, agency | Template test: duplicate the ad, change only the template, same set and audience, at least 2 weeks or about 50 purchases per version; judge on cost per purchase and new-customer share | Vendor method | Consistent with the A/B approach in [10-measurement](10-measurement.md) |
| Marpipe, vendor, 29 May 2026 | Custom catalog video: 1:1 for feed and carousel, 9:16 for Reels and Stories; 1080 px minimum (1440 ideal); 15–30 seconds | Vendor; needs official check | Meta's video guidance in 2.7 gives 4:5, 1:1 and 9:16 and no length |

**A testing habit for catalog creative.** One agency states a testing habit; no numbers are given.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), practice for Advantage+ app campaigns | Do not change the bid strategy and the creative pool in the same week, so the effect of each change can be read | Opinion; no numbers; stated for app campaigns, not catalog ads | No official page covers it; it is a testing habit, not a Meta rule `[P]` |

Sources: F496–F503; F1052

### 3.4 Shops and checkout

The evidence amounts to vendors confirming a mid-2025 move off in-platform checkout and trade press reporting new in-ad checkout plans in 2026; no Meta page found in the sources read confirms any of the 2026 items.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| BigCommerce, vendor, 2025 | Meta said it would discontinue Checkout on Facebook and Instagram on 4 September 2025, after starting in June; checkout carried Meta transaction fees, while orders on the merchant's site do not | Vendor | No Meta page found in the sources read states the fee; Meta's own text gives September 2025 only |
| Trade press, June 2025 | Most shops were to finish by end of August 2025 | Trade press | Differs by days from the vendor date; unresolved |
| GoDataFeed, feed vendor | Native checkout ads with product tags no longer convert in-app; advice: audit variant-level checkout URLs and UTM parameters | Vendor | Agrees with the change; the audit advice follows from 2.8 |
| Trade press, Shoptalk, 24–25 March 2026 | Meta announced in-app checkout for ads (buy tapped and completed inside the app); launch partners PayPal and Stripe, Adyen and Shopify expected later | Trade press; no Meta page found in the sources read | New and unconfirmed; would reverse part of the 2025 change |
| Trade press, 17 June 2026 | Virtual one-time card numbers for checkout on Facebook and Instagram "arriving this summer" | Trade press; no rollout date | Unconfirmed |
| Trade press, 29 July 2026 (API v26.0) | 47 Commerce Order Management endpoints blocked; no replacement documented | Trade press; no matching changelog entry found | Consistent with the loss of post-purchase management in 2.8 |
| Adweek, August 2025 | A former employee alleged Shops ads ROAS was inflated by counting shipping fees as revenue, subsidising bids and undisclosed discounts | One person's allegation; not a finding | No Meta response in the sources read |

Sources: F504–F511; F512, F513.

### 3.5 Does it work? Incrementality and comparisons

The evidence amounts to a set of vendor data sets that point in different directions: retargeting often shows the highest reported ROAS and often the lowest share of incremental conversions; Advantage+ versus manual comparisons favour automation in some data sets and manual in others. All are vendor-sourced and none is catalog-specific unless stated. Method is explained in [10-measurement](10-measurement.md).

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Haus, incrementality vendor, 2025 | 640 tests across brands; Advantage+ versus manual: Advantage+ beat manual in 42% of tests; averaged 12% lower DTC incremental ROAS at 18% lower daily spend; +9% at midpoint but -12% by test end | Vendor; geo-lift is the main method; average brand spent just over USD 1M a month on Meta; covers Advantage+ campaigns generally, not only catalog | Adds a large vendor data set; no independent replication found |
| Haus | For click-only attribution (7-day click, DTC only) Meta under-reports incrementality by about 15%; Advantage+ over-reported revenue by 12 percentage points versus manual after the post-treatment window | Vendor | `[I]` Suggests that platform-reported numbers do not always over-count; Haus's own reading is that the system finds likely buyers well, which is untested |
| Haus | Moving brands from over 75% of spend in one type to about 50/50 cut incremental ROAS by 18%; advises optimising toward the type with the better incremental result | Over a dozen brands; vendor | Opinion on structure |
| TGM, agency | A 6x reported retargeting ROAS where half the buyers would convert anyway is about 3x incremental; one home-goods account moved budget to cold prospecting and blended MER rose from about 1.9x to 2.7x in 90 days | Single anecdote, no controls | `[I]` arithmetic: 6x × 50% = 3x |
| TGM, agency | Own split tests: Advantage+ ROAS 4.25 vs 3.78, 3.14 vs 2.70 and 3.90 vs 2.39 against manual | Dates, spend, method not given | Favours Advantage+; contrasts with Haus's 42% |
| ATTN, agency, 23 March 2026 | 200+ DTC brands, USD 47M+, Q4 2025–Q1 2026: Advantage+ Shopping ROAS 4.2x versus 3.8x; CPC 18% lower; conversion rate 23% higher | No method or significance | Favours Advantage+ |
| Seer, agency, 30 July 2025 | Six accounts, April 2025, USD 1.05M: under the incremental attribution setting Meta reported about 87% of conversions as incremental; a GA4 cross-check gave about 67%; broad targeting and hyper-narrow segments such as retargeting had the lowest incremental share | Small sample | Adds a check on Meta's modelled incrementality; not catalog-specific |
| Crealytics, vendor | Geo test: acquisition activity paused in states covering 16% of US sessions for a month; reported +6% sessions (text truncated); Meta retargeting showed repeat-purchase effects | Vendor; one retailer | Partial |
| Lily AI, vendor, 25 August 2026 | A Meta Advantage+ holdout cross-validated against Meta Conversion Lift returned +21.4% ROAS from rewriting product language in the feed | Vendor selling the product | Adds feed-text evidence; vendor-biased |
| Lebesgue, vendor, 7 September 2026 | Geo test in the UAE: USD 6,695 on Meta; revenue USD 23,344 versus USD 7,766 in the prior period (+200.6%) | Gross change, not incremental | Illustrates the gap between lift and gross change |
| Ovative, agency, 22 October 2025 | A retailer's omnichannel Advantage+ sales campaign: conversion lift test reported 8.8x incremental omnichannel (text truncated) | Vendor | Single case |
| D. Madore, 26 November 2025 | 50 Advantage+ creative campaigns (about USD 2.1M over about 8 months) versus manual controls: average 23% lower cost per conversion | Single post; mostly non-catalog | Related to creative features |

Haus worked example (hypothetical, from the vendor): spend USD 10,000; the platform reports 100 conversions and USD 15,000 (1.5x); a control with no ads produces 40 conversions; incremental result 60 conversions and USD 9,000 (0.9x) `[P]`.

**Andromeda-era test results and catalog performance (2.6).** All of this is from one agency's own accounts or from commentary; it is not controlled evidence about catalog ads. "Andromeda" is a name these sources use for a Meta change they say rolled out in late 2025; none of the sources read defines it, and the platform pages in this part do not mention it.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vaizle, vendor (report dated 31 Dec 2025) `[P]` | Report covers 30 of the author's own tests across 9 active ad accounts between 15 October and 11 December 2025 | Accounts run by the author's agency; mainly ecommerce and D2C, some lead generation | Adds a scale and window; no per-test figures are given, so it cannot be checked against Meta's pages |
| Vaizle, vendor `[P]` | Video-first setups beat static-heavy and carousel-heavy setups after Andromeda | Verdict given without per-test numbers; same window | Not a Meta statement. Meta's page says catalog ads accept video creatives and that catalog videos can be shown with images; it gives no ranking of formats. On Threads, catalog ads cannot use video at all (see above) |
| Vaizle, vendor `[P]` | After Andromeda rolled out, some campaigns underspent or spent in bursts despite healthy budgets | Observed in the author's accounts, ecommerce and lead gen, late 2025 | No Meta page read describes this; do not read it as a rule |
| Vaizle, Account E `[P]` | Advantage+ catalog ROAS 5.72 on INR 57,354.99 spend with 116 purchases. Implied revenue about INR 328,078 and spend per purchase about INR 494 `[I]` | D2C footwear ecommerce with catalog-friendly best-selling items; 15 Oct to 11 Dec 2025; INR | New; a single account, no control group, so it does not show catalog ads caused the result |
| Vaizle, Account G `[P]` | Advantage+ with the all-products catalog spent INR 1,428.79 and produced no purchases | D2C fashion and lifestyle ecommerce; same window | New; very small spend, so no conclusion about the product set. It does fit the official advice to build product sets of relevant products only |
| Haus chief strategy officer, via AdExchanger (29 Oct 2025) `[P]` | Haus's Advantage+ findings do not account for recent Andromeda personalisation updates | Caveat in an opinion article; region not stated | Qualifies the Haus figures in 3.5: they may predate the Andromeda changes |
| Admiral Media, agency `[P]` | Start Advantage+ app campaigns with a cost or install goal; move to value-based bidding and target ROAS only once conversion data is stable | Opinion on app campaigns; no numbers | About app campaigns, not catalog ads; it is consistent with Meta's general advice on stable data but is not a catalog rule |

**Practitioner tests after the Andromeda changes (account data).** Two practitioner reports test structure choices in 2025 accounts; neither is catalog-specific and none changes a platform rule.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vaizle, practitioner insights, 31 December 2025 | 4 to 6 ads per ad set worked better than 1 to 2 | Own accounts; broad, Advantage+ and catalog exploration; Oct-Dec 2025 | Disagrees: Meta's help page on ad volume warns that too many ads each deliver less and prefers one dynamic-creative ad |
| Vaizle, Account D | Open targeting plus video: ROAS 3.659 on INR 12,052.61 with 61 purchases (one line); across the setup 125 purchases, ROAS 2.48 | Own test; D2C snacks; 15 Oct to 11 Dec 2025 | Not covered by platform pages |
| Vaizle, Accounts A and G | Open targeting ROAS 2.28 (INR 18,174.38, 23 purchases); Advantage+ best sellers ROAS 2.36 (INR 8,537.32, 17 purchases); tROAS 4.5 gave 3.98 on INR 3,670.12 (6 purchases) but spend fell below budget | Small samples; apparel and fashion | Not covered by platform pages read |
| Vaizle, Account F tCPA | Rows of 25 purchases at CAC INR 641.62 and 41 at INR 886.33; not every tCPA ad set worked | Education funnel | Not covered by platform pages read |
| Vaizle, Account B | Excluding two regions: ROAS 3.04 (INR 14,051.54, 25 purchases) vs one region only: 1.69 (INR 21,577.73, 27 purchases) | Fragrance; regions anonymised | Not covered |
| Vaizle, summary of 9 accounts | Gender splits and over-segmentation consistently underperformed; Account I lead gen: cheaper CPL but not advised if backend quality disagrees | No figures for the verdict | Not covered by platform pages read |
| Haus (incrementality vendor), AdExchanger, 29 October 2025 | Meta drives almost 20% average lift on the primary KPI; advises testing automation against incrementality | 640 tests, 18 months, geo-lift | Adds the 20% figure to the Haus rows above |
| Admiral Media (agency), undated | About 50 optimisation events in 7 days to exit learning; client cases (e.g. ChatPDF ROAS +320%, CAC -42% after consolidating with value bidding) | App campaigns, agency case studies | The 50 events agrees with platform guidance; cases are not catalog evidence |

Sources: F514–F546; F668–F672, F956, F999; F1647–F1673

### 3.6 Meta's own figures about catalog ads

These figures come from Meta pages or from press reports of Meta statements. Meta published no test design for the first group, so they cannot be compared with each other or with section 3.5.

| Who and when | Claim | Conditions | Relation |
|---|---|---|---|
| Meta, catalog page `[M]`, undated | 17% lower cost per incremental conversion versus single-media ads; 9.3% lower cost per acquisition and 10.8% higher conversion rate with "Show products"; 5.7% higher click-through rate with "Show products" | No test conditions published | Marketing claim |
| Meta `[M]`, undated | Ad sets with catalog product video saw 20% more conversions per dollar; partnership ads combined with catalog ads drove a 19% reduction in cost per action | No design published | Marketing claim |
| Meta `[M]`, undated | Promo codes enabled: 4.6% average lift in conversion rate for small and medium businesses | No method | Marketing claim |
| Meta's figure as reported by a practitioner | USD 4.13 of attributable sales per USD 1 of ad spend, up 25% from 2022, over more than 1 million campaigns, 13–20 April 2026, with randomised experiments cited | The Meta post was not found; method not in the sources read | `[P]` |
| Meta's figure as reported by press, 9 December 2025 | Advertisers in Asia-Pacific get "over three times" return per dollar | No period, sample or method | `[P]` |
| Brand-reported (Unilever, Thailand, trade press) | Omnichannel collaborative ads raised ROAS 2–3x with higher in-store purchases and basket value | No baseline, retailers or period | `[P]` |

Sources: F547, F548, F403; F549; F550–F553.

### 3.7 Reported Meta announcements not confirmed on a Meta page

| Who and when | What is reported | Conditions | Relation |
|---|---|---|---|
| Trade press, Cannes Lions, 23 June 2026 | Meta said product data (title, price, availability, description) becomes the input AI uses to assemble ads across Sales campaigns; an end-to-end creative solution in limited testing | Meta statement as reported; no Meta page found in the sources read | Would make feed quality more important than 2.2 already implies |
| Trade press, 3 June 2026 | Meta Business Agent in WhatsApp, Messenger and Instagram can recommend catalog products and complete sales; Meta said more than 1 million businesses use it | Meta claim as reported | Not read on a Meta page |
| Trade press, March 2026 | Meta testing a Product Insights tool linking ads to SKU-level sales; an EMARKETER estimate cited about +18% for US retail media | Trade press | Not confirmed by Meta in the sources read |
| Agency (Digital Applied) | Meta's AI creative features default to opt-out enrolment, which needs an audit | Agency reading; Meta's terms not quoted | Policy status is in [13-policy-privacy](13-policy-privacy.md) |
| Trade press, March 2026 | Meta testing product set optimisation for retail media (SKUs grouped into sets); a tester reported up to 40% ROAS improvement | Vendor-biased | Meta's developer page lists PSO as generally available for RMN accounts, undated |

Sources: F554–F561.

## 4. Field hypotheses (untested)

Each row is a hypothesis to test, not advice.

### 4.1 Social posts and creator videos `[S]`

The creator material in the sources was summarised by an AI notebook tool from videos, so every row also carries the risk of summary error. Shopify community threads are merchants' own reports.

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Creator tutorials | A match rate of 90% or more is needed for retargeting ads to fire accurately | Compare delivery and cost per result of an ad set at 85% and after fixing IDs to above 90% | Meta says "ideally above 90%" and states no delivery gate |
| Creator | Missing catalog items stop 60% of dynamic retargeting ads from delivering | Compare the share of unmatched events to the delivery of the ad set | No Meta source for the figure |
| Creator | A high match rate "enables" shops and the machine learning of dynamic ads | Not directly testable | A Meta page says a high match rate means most product events can be matched to catalog products, so ads can show the most relevant products; no page found says it enables shops or the machine learning |
| Creator case study | Combining catalogs lifted a store's match rate from 45% to 90%+ | Merge catalogs in a test account, record the rate before and after | Consistent with Meta's one-catalog advice; no account data shown |
| Creators | Carousel is the best-performing catalog format; slideshow use has declined | A/B test carousel against collection at equal budget | Meta shows only that it may auto-convert a carousel into a slideshow |
| Creators | Run 5–10 copy variations per catalog ad set; test with 5% of capital | Test with a small budget; compare cost per purchase | Meta gives no count |
| Social, relayed from trade press | Meta would turn on Product Browsing for existing ads on 28 October 2026, so clicks may open Meta-hosted product pages | Look for the setting in Ads Manager | No Meta page found says so |
| Social, relayed | From November 2026 product videos are used automatically in new catalog ads and several Meta AI edits are on by default; advertisers have been liable for AI edits since 30 October | Compare ad previews before and after; read the terms | Meta says the product-video setting was removed for new ads (undated); the AI-edit liability terms are on hold on Meta's own pages as of 30 November 2026, see [13-policy-privacy](13-policy-privacy.md) |
| Social, vendor, no slide seen | An internal Meta slide says product-level video makes catalog-ad spend work 20% harder | Run catalog ads with and without video on equal sets | Meta's own page says 20% more conversions per dollar (3.6) |
| Social, relayed | Dynamic overlays added in Facebook Feed in April 2025; creator intro cards in catalog carousels in August 2025; Stripe-powered in-ad checkout in March 2026 | Not applicable (dated reports) | Meta's overlay page gives no date |
| Merchant in a Shopify thread | Mark out-of-stock products as sold out instead of archiving, so ads continue without dead links; use a data feed URL rather than CSV uploads | Archive and un-archive a test item and watch ad delivery | The first half agrees with Meta's out-of-stock advice |
| Merchant reply | Exclude items whose availability is "out of stock" or whose link returns 404 through Manage Rules in a data source | Add the rule and check the upload summary | No Meta page found says so |
| Creators | A VPN resolves regional shop unavailability during onboarding | Do not test; may break terms | Not Meta guidance |
| Meta video, as summarised by an AI notebook tool | Shops ads cut incremental conversion cost by 13% in a US ecommerce and packaged goods test | Find the video or test report and check the figure on a Meta page | Stated in the summary only; not checked on a page |
| Video, "How To Create A Custom DPA Catalog From Scratch for Facebook Ads in 2026" `[S]` | Standard 4×5 product images show white bars unless custom catalog frames or feeds are applied | Run the same product with a 4:5 image and a 1:1 image and compare previews on each placement | Partly agrees: 2.7 gives the cropping and fill options; no page found describes white bars as the default |
| Same video `[S]` | Images from a custom catalog CSV feed are cropped to 1:1 in standard Meta ad previews | Preview a non-square image in each placement | Disagrees as a general rule: Meta says Instagram Stories catalog ads are cropped to 1:1, and Facebook image ads with flexible ratio off are cropped to 1.91:1. The claim is true only for Stories |
| Same video `[S]` | Customer-photo (UGC) catalog feeds updated continuously help scale dynamic product ads through creative diversity | Add UGC images to a test product set and compare with a control set | New; Meta says nothing about it |
| Same video `[S]` | Custom video product feeds can be made by putting video URLs in a catalog spreadsheet | Upload a feed with `video[0].url` and check the product's videos | Agrees with the `video[0].url` field in 2.2.3 |
| Same video `[S]` | Keyword-rich product titles act like search optimisation and tell the algorithm whom to target | Rewrite titles for half the products and compare results | New; no Meta page says titles steer targeting |
| Video, "How to Create Advantage+ Catalog Ads in Meta (Step-by-Step Guide)" `[S]` | Catalogs are created through Shopify, WooCommerce or manually in Commerce Manager | Confirm in Commerce Manager | Agrees with the list of sources in 2.2.1 (which is longer) |
| Same video `[S]` | Running catalog ads needs a catalog, a connected website or Shopify store, and a Meta tracking pixel | Create a catalog without a Pixel and try to publish | Partly agrees: a Pixel or SDK is required for Advantage+ catalog ads and match rate, but not to create a catalog |
| Videos on product sets `[S]` | Product sets group items by category, brand, availability, size, colour, price or custom label, can keep products together in one carousel, and filtering by country avoids showing the wrong currency symbol to international audiences | Build a set for each audience and compare | Partly agrees with the product-set section (2.5); the currency point matches the official note that one feed holds one currency |
| Video, "How to Create Product Sets in Meta Advantage+ Catalog Ads" `[S]` | Meta AI predicts buyer interest and shows those products first in carousels | Compare carousel order across viewers | Agrees with the official statement that Meta chooses products per person; the ordering detail is not published |
| Video, "How to Setup Facebook Catalog Ads (2025)" `[S]` | A linked Meta pixel is required so the platform learns which users view and buy products | Create and fill a catalog with no Pixel | Contradicted for catalog creation: a catalog can be filled by feed, partner platform, website, social media, Batch API or Pixel, and the Pixel is not required to create one. For product retargeting, Meta needs Pixel or App Events signals |
| Creative testing video (with Jon Loomer), 2026 `[S]` | Linking video ads to a product catalog lets Meta tools create creative variations across placements automatically | Link a catalog to a video ad in a test ad set and compare the previews per placement | Partly supported: 2.7 says Meta shows product video or image by likelihood of response |
| Advantage+ catalog ads walkthrough video `[S]` | Three main formats: single image, carousel, collection with an Instant Experience | Check the format list in Ad setup | Agrees with the formats in 2.6; quotes the platform |
| Same video `[S]` | Editing catalog image templates lets you add a PNG logo or discount badges, control cropping and pick background colours | Open a template in Commerce Manager and look for the controls | Agrees with the template layers in 2.7; quotes the platform |

Sources: F562–F576; F484–F486, F150, F577, F151, F578–F585; F586, F587, F494, F588–F590; F591–F597, F512, F598, F513, F599–F602; F919–F926, F957–F960; F1053–F1055.

### 4.2 AI-assistant answers `[A]`

These are answers from Meta's AI business assistant, not confirmed by a Meta page.

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Meta AI assistant | Stale availability is the most common reason eligible products stop delivering | Check the Diagnostics view before each delivery drop | No Meta page ranks causes |
| Meta AI assistant | Match-rate causes include ID format mismatch, missing variants, a stale feed, missing `content_type` and out-of-stock or removed products | Audit each against the event and catalog rows | Overlaps with Meta's list in 2.4 |
| Meta AI assistant | InitiateCheckout is also a required event | Run a test catalog with and without it and read the Events tab | Meta lists three required events |
| Meta AI assistant | Product data versions: up to 10 per catalog, each creating a set named "Products with [version name] version" | Look for the feature in Commerce Manager | No other source found |
| Meta AI assistant | Collection ads with a storefront experience, "Order dynamically", show the 2–4 products most likely to drive a purchase | Create a collection ad and inspect the ordering option | No other source found |
| Meta AI assistant | Shops availability: the full experience limited to the United States; beta in about 20 further countries; Shops ads unavailable in Ukraine and Indonesia; a shop's location follows its commerce account | Check the Commerce Manager country list | no Meta page found in the sources read gives a country list |
| Meta AI assistant (internal page cited) | Checkout ads ("Proceed to checkout") in Instagram Feed and Explore, US only | Not testable until public documentation exists | Conflicts in spirit with the September 2025 change |
| Meta AI assistant | A prospecting-plus-retargeting campaign holds separate ad sets with their own sets and datasets; changes to a merchant's main catalog update shared segments automatically | Inspect a campaign; edit a shared catalog | Consistent with the developer pages |
| Meta AI, quoting catalog data specification articles `[A]` | Each product can have up to 20 image fields, `image[0].url` to `image[19].url` | Upload a product with 21 images and check which are kept | Meta pages give 10, 20 and 50 as the extra-image limit (2.2.3); this answer does not settle it |
| Meta AI, same source `[A]` | Product images must be JPEG or PNG, at least 500 × 500 pixels and under 8 MB | Upload a 520 × 520 image | Agrees with the `image_link` row in 2.2.3; the 600-pixel rule for catalog ads (above) is stricter |
| Meta AI assistant `[A]` | Ads showing product media (Advantage+ catalog ads) require ViewContent, AddToCart and Purchase Pixel events; the assistant cites a Help Centre article | Read the catalog's event diagnostics | Section 2.4 names a check for these three events; the article itself was not seen |
| Meta AI assistant `[A]` | Shops ads are learning limited unless they reach 17 website purchases and 5 Meta purchases within 7 days | Read the delivery status of a Shops ad set after 7 days | A Meta Help Centre page states that a Shops ad set is learning limited if it has not produced at least 17 purchases through the website and 5 through Meta after 7 days [M] ([source](https://www.facebook.com/business/help/269269737396981)); the general figure is about 50 results in 7 days (section 5) |
| Meta AI assistant `[A]` | Send `content_type` for best delivery, though the Help Centre does not mark it required | Compare delivery with and without it on a test catalog | Agrees with the note in section 5 that the Help Centre and developer FAQ disagree |
| Meta AI assistant `[A]` | The 20-image limit applies across catalog verticals (products, apps, publications) | Upload 21 extra images to an item in each catalog type | Matches the 20 in the articles and publications reference; not reconciled with the 10 in the best-practice page |

Sources: F603, F604, F180, F605–F610; F262–F265, F611–F614, F266, F615, F267, F616–F629, F397–F401; F917, F918; F1051, F1106, F1195, F1196.

## 5. What is not known

**Meta does not publish (as far as the sources read for this knowledge base show):**
- A match rate below which catalog ad delivery stops or is limited. Only recommendations (75%, 90%) and programme targets exist.
- How the model chooses products for a person, and what weight each event type has.
- A catalog-specific learning threshold. The general rule (about 50 results in 7 days after a significant edit) and the Shops ads thresholds exist; nothing for catalog ad sets in particular.
- Rate limits for the Feed, Batch and Diagnostics APIs; the numeric limits of the Batch API come from the changelog only (30 MB, 5,000 items per request) and no reference page giving them was found.
- Hard caps on the number of products per catalog or of catalogs per business (only the one-million-per-feed recommendation and 800 variants per feed were found).
- Any test design for Meta's catalog-ad performance claims (3.6).
- A review turnaround for data-source approval beyond "typically a few days".
- Feed specifications for travel (flights, destinations) and property catalogs, the required vehicle fields for automotive catalogs (the setup pages in 2.11 do not list them), and item-type reference pages for services and activities, which no source read for this knowledge base covers; the fields and limits for apps, articles and publications and media titles are in 2.2 and 2.12.
- Whether feed formats include XLSX (Help Centre) or not (developer reference).

**Conflicts between Meta's own pages that are not settled:**
- Whether `content_type` is optional (Help Centre) or required (developer FAQ). This module treats it as required in practice.
- Whether product-group events count toward the variant-level match rate (only merchant reports address it).
- The number of additional images: the developer field reference says 50, a commerce-platform best-practice page 10 and the articles and publications reference 20; no page says which applies to which catalog type or placement (2.2.3, 2.7).
- The units of the `rich_text_description` limit: the developer field reference is read as 9,999 bytes after sanitising (2.2.3), but the 2026-12-05 check of the earlier open questions still lists the units as not known `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/reference.md)).
- Whether the Help Centre page that lists "Website and shop" under the Sales objective, with the Purchase event only, reflects the current Ads Manager screen (2.8).
- The Shops checkout transaction fee: no Meta page read states it. Two developer pages date the end of checkout to 4 September 2025 (2.8).
- Item-level feed fields and types for media-title catalogs: on update `price` and `sale_price` are integers in the smallest currency unit (2.12); the type of `tags` (an array or a comma-separated string) and whether the string form of `price` applies to other calls are not settled; check the Items Batch reference before writing.
- Unresolved naming: the automotive catalog type is called Auto in one page and Automotive in another.

**Waiting for verification:**
- Whether the 9 July and 10 August 2026 hotel catalog milestones were completed.
- Whether in-app checkout for ads (March 2026 reports) and virtual card numbers (June 2026 reports) launched.
- Whether Product Browsing was switched on for existing ads on 28 October 2026.
- The status of checkout-related Graph API endpoints after v26.0 (29 July 2026): only trade press addresses it.
- Offer ads (older format): no Help Centre page on them was found in the sources read; a search snippet said they were deprecated in 2021 (unverified).
- No controlled, independent comparison of Advantage+ catalog ads against manual product ads, prospecting against retargeting, or product-video against static creative exists in the sources read; all tests are vendor or single account.
- No independent measure of collaborative ads or promotions; the 4.6% promo-code lift and the Thailand case have no method or baseline.

**Open points from later platform pages:**
- Whether the `vertical` field can be omitted when creating a catalog through the API: a developer page states that `vertical` is required when creating a catalog through the API [M] ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/get-started/supported-products-services.md)); the other page that gives `commerce` as the default is not reconciled with it.
- Whether the Commerce Manager catalog types and the API vertical values are the same list; the API list has values (such as adoptable pets and offer items) that Commerce Manager types do not show.
- The value that clears a stored `wa_compliance_category`, and the `disabled_capabilities` values for Marketplace and Instagram tagging; only `da` and `mini_shops` appear on the pages read.
- The names of tabs where item issues are listed: the developer page says Issues, a Help Centre page says Actions.
- How the two category-depth rules and the earlier advice of "ideally two to three levels" interact when a catalog has only one level in Meta's list.
- Andromeda is not defined by any platform page read; there are no per-test figures, no control groups and no catalog-specific results.
- When the Threads limits (no video, no static cards, no engagement actions) will change: the page says "currently" without a date.
- Whether the 30 MiB image and 500 MiB video upload limits apply to feed fields or only to the Ads connector upload tool.
- Whether the `PROMOTIONS` generic feed type and the `OFFER` Offers API feed type are the same thing under two names.
- Meta states that as of September 2025 Shops on Facebook and Instagram use website checkout, where buyers are sent to the seller's own website to complete the purchase [M] ([source](https://www.facebook.com/business/help/1314349509894768)); which of the onsite-checkout rules (quantity to sell for checkout surfaces, `native_commerce`, `cancel_order`, allow list, onsite regions, 30-minute buffer, refund rules) still apply, and whether Order Management endpoints were blocked at API v26.0, is not known.
- What the "agreed strategy" for `availability` and `quantity_to_sell_on_facebook` is, and how order-level discounts are spread across line items.
- What MBE stands for in the partner integration page.
- Any Meta threshold for Event Match Quality before launching profit optimisation; Meta states none.
- Whether the "ad template" `additional_image_index` has a documented maximum value.
- Whether `custom_number` accepts negatives: two developer pages disagree (0 upward vs plus or minus 4,294,967,296).
- The internal size limit for a video after compression, which Meta does not state.
- How to clear a stored `wa_compliance_category`, and whether omitting `disabled_capabilities` ever re-enables a capability: no page says.
- The documented `review_status_reason` values beyond `UNKNOWN`, and how many test accounts one Business Manager may hold.
- Instagram Shopping approval status: not available through the commerce API [M] ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/platforms/onboarding/troubleshooting.md)).
- Whether the Vaizle results hold for catalog ads: the accounts were not catalog-only.

## 6. Check yourself

1. A shop's Pixel sends `ViewContent` with `content_ids: ['tee-shirt']` and `content_type: 'product'`, but the catalog's items are `tee-S-red`, `tee-M-red` and so on, with `item_group_id` `tee-shirt`. What happens and what are two ways to fix it?
   *Answer:* Meta looks for an item whose `id` is `tee-shirt`; there is none, so the event is unmatched and the match rate falls. Either send the variant ID with `content_type` `product`, or send the group ID with `content_type` `product_group` so it is compared with `item_group_id`. Meta states that a type/ID mismatch breaks matching; whether group-level events count in the variant-level card is not documented.
2. 1,000 ViewContent events in 28 days, 870 with IDs that exist in the catalog. Compute the match rate and say which band it is in.
   *Answer:* 870 ÷ 1,000 = 87%. Commerce Manager's bands: 75% to under 90% is "could be improved".
3. A weekly full replace upload of a feed is missing 40 products that were in last week's file. What happens, and what would happen with an update upload?
   *Answer:* Replace deletes the 40 missing products; update ignores them, so they stay.
4. Why does Meta recommend a single catalog even when a business has several product lines?
   *Answer:* Several catalogs on one Pixel can each show a lower match rate and split events; Meta recommends one catalog for consistency, with separate catalogs only for different catalog types.
5. You set a product set with the filter "title contains skate" and expect it to include "skateboard". Does it? What else should you check before launching an ad on the set?
   *Answer:* No: "contains" matches whole words only. Check that the set has at least 4 unique, valid products for a collection (2 for a carousel) and that it will not shrink because the set is filter-based.
6. Your prospecting ad set excludes all website visitors. What does Meta recommend instead, and what is the mechanism?
   *Answer:* Meta says not to exclude all visitors and to exclude recent purchasers (10 days in its example). Excluding all visitors removes people close to buying, which Meta says helps relevance, while excluding purchasers avoids showing ads for what they already bought.
7. Why is a 6x retargeting ROAS not by itself evidence that retargeting works?
   *Answer:* Reported ROAS counts conversions that would have happened anyway. A vendor example: if half of buyers would have bought anyway, 6x reported is about 3x incremental. Only a holdout or lift test measures it (see [10-measurement](10-measurement.md)).
8. A developer page says Meta processes payment for Shops orders and another says all purchases happen on the website. Which is current and how do you know?
   *Answer:* The later one: Meta's Help Centre says that as of September 2025 Shops use website checkout. The earlier model's pages remain in the developer documentation.
9. A collaborative ads campaign shows "Catalog is not CPAS compliant". Whose job is it to fix it?
   *Answer:* The retail partner's; the brand cannot, because the Pixel and events belong to the partner and lack required parameters.
10. Why can you not rely on a scheduled feed alone for stock that sells out in minutes?
    *Answer:* A scheduled fetch cannot run more than hourly; for faster changes use the Batch API, keeping volatile fields (stock) there and the rest in the feed, with no field in both.

**11. What is the minimum image size for Advantage+ catalog ads, and how does it differ from the feed's acceptance size?**
A: Product feed images must be at least 600 pixels in width and height for Advantage+ catalog ads. The feed itself accepts images of at least 500 x 500 pixels.

**12. You send a stock figure of 10 and two orders arrive that you have not yet acknowledged. How does Meta count what is available?**
A: Available inventory is the inventory you provided minus orders not yet acknowledged. After you acknowledge an order, you get a 30-minute buffer before it is removed from the counter, so you can send an updated stock figure.

**13. A product shows "Hidden in Shops". Can it still appear in ads?**
A: Yes. It means you hid the product in your shop only, and it can still appear in ads if otherwise eligible. Out-of-stock products, by contrast, do not appear in ads.

**14. You upload an update file to remove a sale price. What should you do, and what should you avoid?**
A: Set `sale_price` to 0 or empty and upload the file. Do not delete the whole `sale_price` column, because an update upload ignores fields missing from the file and the old sale price would stay.

**15. By what date must hotel catalogs managed through the API be migrated, and what happens afterwards?**
A: Migration must be complete by 10 February 2027. After that, only the new hotel catalog assets can be managed and legacy catalog management is blocked, though historical data on legacy catalogs stays readable.

**16. A purchase contains 3 units of a product with an `estimated_margin` of 6.50 USD. How much margin does Meta count for that line?**
A: Meta multiplies the margin by the quantity in `contents`, so 3 x 6.50 = 19.50 USD.

## 7. Connects to

- [02-signals](02-signals.md): content IDs travel in Pixel and Conversions API events; match rate depends on that set-up and is separate from Event Match Quality.
- [03-campaign-structure](03-campaign-structure.md): Advantage+ sales campaigns use the catalog; the staged retirement of legacy Advantage+ shopping campaigns and the 50-ads limit apply here.
- [04-bidding-budget](04-bidding-budget.md): value optimisation for profit (section 2.13) links to section 2.3 there.
- [05-audiences](05-audiences.md): catalog retargeting and exclusions are custom-audience choices; Advantage+ audience turns detailed targeting into suggestions.
- [06-creative](06-creative.md): the creative tools in 2.7 are the catalog-specific part of creative; fatigue and testing rules carry over.
- [10-measurement](10-measurement.md): incrementality and attribution explain why reported retargeting ROAS and holdout lift differ (3.5).
- [11-diagnostics](11-diagnostics.md): the match-rate bands, the Diagnostics view and the delivery warnings are the first checks for a catalog campaign that does not deliver.
- [13-policy-privacy](13-policy-privacy.md): the product-feed policy review, Commerce Policies, and the AI-feature terms.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/07-catalog-commerce.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.2.3 category fields | Most specific category, "ideally two to three levels deep" | `google_product_category` must be at least 2 levels deep and `fb_product_category` at least 3 when a third level exists; the Google category must come from Meta's latest downloadable list | F769, F779, F780, F783–F804, F813, F814 |
| 2.2.3 `additional_image_link` | Meta's pages give 10, 20 and 50 as the limit; no single figure can be stated | The developer field reference allows up to 50 additional image URLs; a best-practice page says 10 and the articles and publications reference says 20; the pages are not reconciled | F1261, F1301, F1306, F1309, F1310, F1342, F1343, F1352–F1354 |
| 2.2.3 `rich_text_description` | Not settled whether the limit counts characters or bytes | The developer field reference gives 9,999 bytes after sanitising, counting markup and entities; the check of the earlier open questions still lists the units as not known (section 5) | F1261, F1301, F1306, F1309, F1310, F1342, F1343, F1352–F1354; [reference](https://developers.facebook.com/documentation/ads-commerce/catalog/reference.md) |
| 2.2.3 `availability`, `condition` | Help Centre lists two availability values and three condition values; the developer reference lists more | Developer reference: `in stock`, `out of stock`, `preorder` (eligible integrations only); `new`, `refurbished`, `used`, `used_like_new`, `used_good`, `used_fair`, `cpo`, `open_box_new` | F1261, F1301, F1306, F1309, F1310, F1342, F1343, F1352–F1354 |
| 2.2.4 cadence | Meta gives two cadence recommendations that differ | Daily replace plus more frequent updates is recommended; an hourly update with a weekly or monthly replace is also allowed; replace and update at least 10 minutes apart on one feed | [daily replace](https://www.facebook.com/business/help/397103717129942); [hourly update](https://www.facebook.com/business/help/2284463181837648) |
| 2.2.3 `image_link`, 2.6 | `image_link` at least 500 × 500 px was the only image size given | 500 × 500 px is the feed's acceptance size; Advantage+ catalog ads need at least 600 × 600 px; a smaller image causes no error but Instagram does not deliver the ad with it | F659, F662, F923, F976, F978 |
| 2.8 | Omitting `quantity_to_sell_on_facebook` is a mistake (no consequence stated) | A product without quantity to sell cannot be tagged or bought on Facebook Shop or Instagram Shopping and does not appear on checkout surfaces; it can still be used in Advantage+ catalog ads without checkout | F1056–F1059, F1061–F1072, F1074, F1077–F1079, F1081–F1096, F1098–F1105, F1111, F1112, F1149, F1197–F1199 |
| 2.1 and 5 | A Pixel or SDK connection: Meta's list says required; one vendor called it "optional but recommended" | A Meta page lists the catalogue in Commerce Manager, the pixel installed with required events, the SDK for a mobile app, and the pixel or SDK connected to the catalogue | [Meta page](https://help.instagram.com/321000045119159) |
| 2.7 and 5 | Not settled whether product video replaces the hero image when likely to improve cost per result, or is shown by likelihood of response | One Meta page says product-media ads show whichever image or video a person is more likely to respond to; another says Allow product video is on by default and videos replace images when likely to improve cost per result | [page 1](https://www.facebook.com/business/help/1425663274646029); [page 2](https://help.instagram.com/321000045119159) |
| 2.8 and 5 | Not known whether Shops ads support more than the Purchase event or keep a "Website and shop" destination | A Help Centre page lists Website and shop under the Sales objective with the Purchase conversion event and Click-through attribution only; whether it reflects the current screen is not known | [Meta page](https://www.facebook.com/business/help/416997652473726) |
| 2.9 and 5 | Not known whether "Extended Audience Retargeting" and "Retailer custom audiences" are separate products | They are separate Partner Premium Options (retailer add-ons), each with its own field in the API update call | [Meta page](https://developers.facebook.com/documentation/ads-commerce/marketing-api/collaborative-ads/partner-premium-options.md) |
| 2.8 and 5 | The exact day checkout ended (end of August or 4 September 2025) was not known; no Meta page stated the fee | Two developer pages state 4 September 2025 and that buyers go to sellers' own websites; the fee is still not stated | [architecture](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/concepts/architecture.md); [project guide](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/project-guide.md) |
| 2.12 and 5 | Media-title `price` (string with currency or integer) and `tags` (array or string) conflict | On update `price` and `sale_price` are integers in the smallest currency unit; the type of `tags` is not settled | [media titles reference](https://developers.facebook.com/documentation/ads-commerce/catalog/reference/media-titles.md) |
| 4.1 | A high match rate "enables" shops and the machine learning: no Meta page found says so | A Meta page says a high match rate means most product events can be matched to catalog products so ads can show the most relevant products; no page says it enables shops or the machine learning | [Meta page](https://www.facebook.com/business/help/1183006658734497) |
| 2.11 | Only the overview of travel, automotive and real estate catalogs is documented; no field specifications found | Automotive setup rules, template tags, Pixel event rules and hotel migration steps are on Meta pages; travel and real estate fields and the required vehicle fields are still not found | F1146–F1148, F1151–F1159, F1161–F1179, F1208; F1520–F1571 |
| 5 | Feed specifications for automotive, property and travel catalogs, and item-type pages for apps, articles, services and activities: none read | Fields and limits for articles and publications, apps and software and media titles are in 2.2 and 2.12; travel, property, services and activities are still not covered | F1008, F1013, F1107–F1110, F1145, F1180–F1192; F1249–F1263 |

**Added** (nothing earlier is replaced). The dated items below are as the pages state them.

No page read for this change set carries a change date after 1 December 2026. The table lists the dated items that are new to this module or that add detail to something it already dates, in date order. Dates are as the platform's pages state them; "as of December 2026" applies to anything not dated.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| 21 March 2022 | Instagram in-stream video ads stopped being available. | 2.6 formats: do not plan Instagram in-stream placements for catalog video. | [M] |
| 7 May 2024 | Meta announced that image expansion (named as one of the generative-AI creative features) is available on Reels and Feed on Instagram and Facebook, and can work with text overlays; updated generative AI features were to arrive in Ads Manager through Advantage+ creative. The same date is attached to the statement that Advantage+ catalog ads accept video creatives such as branded or customer-demonstration videos, not only static images. | 2.6 formats and 2.7 creative tools. | [M] |
| 10 August 2026 (target) | Target window for hotel-catalog asset cloning and ID-mapping delivery to finish. This module records this date; the new detail is what you must change (see 2.11). | 2.11 hotel catalog migration. | [M] |
| 10 February 2027 | After this date only the new hotel catalog assets can be managed, because legacy catalog management is blocked. Historical data on legacy catalogs stays readable. | 2.11 hotel catalog migration. | [M] |
| API v27 and later | The `/{catalog_id}/batch` endpoint is unavailable. Meta tells developers to move to `/items_batch` before upgrading. | 2.2.4 Batch API. | [M] |

Sources: F630, F634–F645, F652, F658, F663, F666, F667, F675, F745–F754, F775, F932, F998.
