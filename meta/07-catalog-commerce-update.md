# 07 — Catalog and commerce: December 2026 update

Verified on: 2026-12-05 · Supplement to [07 — Catalog and commerce](07-catalog-commerce.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (5 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.2: the field limits the module left open are now settled: up to 50 additional images, a `rich_text_description` limit of 9,999 bytes after sanitising, and fixed lists of allowed `availability` and `condition` values. `[M]`
- Section 2.2: category depth changed from "ideally two to three levels" to minimums: `google_product_category` at least 2 levels deep, `fb_product_category` at least 3 when a third level exists. `[M]`
- Section 2.2: country feeds and language feeds override only the fields that differ, attached to the main row by the same content ID. Localised data is kept up to 90 days after a product leaves the main feed. `[M]`
- Section 2.2 and 2.8: quantity to sell is now explained in full, including the calculation (inventory you provided minus unacknowledged orders), the 30-minute buffer after acknowledging an order, and the risk of overselling. A product without it cannot be tagged or bought in Shops. `[M]`
- Section 2.3: new diagnostic tools and statuses: the Product Feed Debug Tool, `event_stats` and `da_checks` for finding content IDs that fail to match, and the `disabled_capabilities` field that hides a product from one surface (`da` for Advantage+ catalog ads). "Hidden in Shops" and "Not eligible for Shops" do not stop a product appearing in ads. `[M]`
- Section 2.6: the minimum image size for Advantage+ catalog ads is 600 pixels, against 500 for feed acceptance. Instagram delivery of Facebook Feed catalog ads and Threads delivery have detailed new limits. `[M]` `[I]`
- Section 2.7 and 2.6: new API rules for image templates, Advantage+ creative for catalog and Instant Experiences. `[M]`
- Section 2.10: the offers integration defines how a platform partner sends seller discounts to Meta, with new rules for calculation, refunds and identifiers. `[M]`
- Section 2.11: hotel catalog migration steps are now concrete. The API route is a downloadable ID mapping file, templates must be validated, and legacy catalog management is blocked after 10 February 2027. Automotive ads gain template tags and Pixel event rules. `[M]`
- Section 2.12: the review feed, shipping profiles and navigation menus are new generic feed types, along with new catalog types for articles, apps and media titles. `[M]`
- Section 2.13: value optimisation for profit uses a margin you attach to each product, multiplied by the quantity in each purchase. `[M]` `[I]`
- Section 2.6: practitioner reports on "Andromeda" changes in catalog advertising are not controlled evidence, and no platform page defines Andromeda. `[P]`

### New terms

- [**country feed**](14-glossary.md#country-feed): an extra feed that overrides certain main-feed fields, such as price, title and description, for viewers in one country. `[M]`
- [**language feed**](14-glossary.md#language-feed): an extra feed that overrides certain main-feed fields for viewers who use one language. `[M]`
- [**quantity to sell**](14-glossary.md#quantity-to-sell): the number of units of a product that Meta may sell for you, held in the `quantity_to_sell_on_facebook` field, which replaces the older `inventory` field. `[M]`
- [**offers integration**](14-glossary.md#offers-integration): the way a platform partner sends sellers' discounts to Meta so they show on Meta's shopping surfaces and flow correctly through orders. `[M]`
- [**review feed**](14-glossary.md#review-feed): a file in which a platform or seller sends customer product reviews to Meta so they can show on the shop. `[M]`
- [**value optimisation for profit**](14-glossary.md#value-optimisation-for-profit): telling Meta how much profit each product makes, through a margin per product in the catalog feed, so that delivery aims at profit rather than revenue. `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [07 — Catalog and commerce, sections 2.2, 2.6 and 2.11](07-catalog-commerce.md) · **What changed:** dated items and new migration details

No page read for this update carries a change date after 1 December 2026. The table therefore lists the dated items that are new to the module or that add detail to something the module already dates, in date order. Dates are as the platform's pages state them; "as of December 2026" applies to anything not dated.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 21 March 2022 | Instagram in-stream video ads stopped being available. | 2.6 formats: do not plan Instagram in-stream placements for catalog video. | [M] |
| 7 May 2024 | Meta announced that image expansion (named as one of the generative-AI creative features) is available on Reels and Feed on Instagram and Facebook, and can work with text overlays; updated generative AI features were to arrive in Ads Manager through Advantage+ creative. The same date is attached to the statement that Advantage+ catalog ads accept video creatives such as branded or customer-demonstration videos, not only static images. | 2.6 formats and 2.7 creative tools. | [M] |
| 10 August 2026 (target) | Target window for hotel-catalog asset cloning and ID-mapping delivery to finish. The module records this date; the new detail is what you must change (see below). | 2.11 hotel catalog migration. | [M] |
| 10 February 2027 | After this date only the new hotel catalog assets can be managed, because legacy catalog management is blocked. Historical data on legacy catalogs stays readable. | 2.11 hotel catalog migration. | [M] |
| API v27 and later | The `/{catalog_id}/batch` endpoint is unavailable. Meta tells developers to move to `/items_batch` before upgrading. | 2.2.4 Batch API. | [M] |

Sources: F13, F14, F16, F34, F37, F38, F119, F146, F369.

#### Hotel catalog migration: what to do (new detail)
The module gives the schedule. The partner guide adds the steps and the rules that decide whether your ads and reports keep working `[M]`.

**Who must act.** A catalog managed only in Commerce Manager needs no action, because Meta migrates it automatically `[M]`. Anyone who manages hotel catalogs through the API or a feed must update their calls `[M]`.

**What does not change.** Feed uploads stay CSV, TSV or XML; feed field names do not change; dynamic product-set filters keep the same syntax; product-set filter rules and product counts carry over to the new catalog `[M]`. Existing ads keep running during migration and resolve items through the mapped new catalogs `[M]`.

**What does change.**
1. **Get the mappings.** In the migration dialog, tick each hotel catalog whose mappings you want and select Download mappings `[M]`. Businesses that use the API receive the asset ID mappings as one CSV file with the columns `legacy_asset_id`, `new_asset_id`, `asset_type`, `legacy_catalog_id` and `business_id` `[M]`. Product sets are recreated in the new catalog and their mappings arrive with the catalog mappings `[M]`.
2. **Point your code at the new IDs.** All Catalog Management API calls must reference the new asset IDs; feed URL endpoints must reference the new catalog ID `[M]`.
3. **Point new ads at the new catalog.** When you create or update ads, set the campaign `promoted_object.product_catalog_id` to the new catalog ID and the ad set `product_set_id` to a product set inside the new catalog `[M]`. New ads must use the new catalog and product set IDs; existing ads keep their legacy IDs until they expire `[M]`. Meta recommends creating new ads against the new catalog after cutover for best performance `[M]`.
4. **Expect two catalogs for a while.** During the double-write period Meta automatically copies changes from the legacy catalog to the new one `[M]`. After the transition period only new catalog data is active `[M]`. New reporting data accrues on the new catalogs `[M]`.

**Reporting.** To separate legacy from new results, add the `product_catalog_id` filter to insights requests. To see one combined figure, Meta recommends tracking performance by retailer or advertiser ID, which combines both catalogs `[M]`.

Worked example `[I]`: an advertiser has legacy catalog A (spend USD 4,000 in the month) and, after cloning, new catalog B (USD 1,000). Filtering by `product_catalog_id` shows USD 4,000 and USD 1,000 separately; grouping by advertiser ID shows USD 5,000, which is the figure to compare with the previous month.

Sources: F5–F14, F46, F116–F118, F120–F125, F303.

#### Other items placed here by date or topic
- **Instagram Shopping onboarding.** A seller that has no eligible Instagram account before starting Meta's merchant onboarding (MBE) cannot onboard into Instagram Shopping, but can add the channel later in the MBE management view. The Instagram account must be approved for Shopping, otherwise there is no Instagram distribution and no commerce orders `[M]`. This sits beside the Shops material in module section 2.8.
- **The commerce architecture page is itself marked deprecated.** It states that checkout on Facebook and Instagram ends on 4 September 2025 and that buyers go to sellers' own websites `[M]`. The module already records the change; the point here is that developer pages may carry a deprecation notice.
- **Disconnecting an event source** stops its signals from being matched against catalog products `[M]` (see 2.3).

Sources: F1, F15, F23, F29.

### 2.1 What a catalog is
**Module section:** [07 — Catalog and commerce, section 2.1](07-catalog-commerce.md) · **What changed:** new feature detail and new rules (API vertical list, one-catalog consequences, commerce account links)

The module says to keep one catalog and to choose its type carefully. This update adds the programming-interface names for catalog types, two consequences of the one-catalog rule that the module does not state, and the account links behind a Shop.

#### Catalog verticals in the programming interface (new)
The module lists the types you see in Commerce Manager (Products, Travel, Automotive and so on) and says it is not stated whether these match the "verticals" of the interface. Meta's command-line tool for ads gives one list of vertical values: `adoptable_pets`, `commerce` (the default), `destinations`, `flights`, `generic`, `home_listings`, `hotels`, `local_service_businesses`, `offer_items`, `offline_commerce`, `transactable_items` and `vehicles` `[M]`. A second developer page says the `vertical` field is required when you create a catalog through the API `[M]`. The two pages disagree on whether the field can be left out and fall back to `commerce`; no page found says which is current, so set the field explicitly `[I]`. The list is longer than the Commerce Manager list (it includes pets, offer items and transactable items), so the two lists are still not shown to be the same thing.

A catalog must have at least one product category for its items `[M]`. Developer feeds can also be created with new feed type values: `MEDIA_TITLE`, `APP_AND_SOFTWARE`, `ARTICLE_AND_PUBLICATION`, `SERVICE` and `ACTIVITY`; the page introduces the list with "such as", so it is partial `[M]`. The Batch API accepts the same values as `item_type` `[M]`.

#### Consequences of "one catalog" (new)
The module gives the recommendation and the match-rate reason. Meta's catalog page adds these reasons and limits `[M]`:
- Everything in one catalog can be viewed and managed in one place, and all products are then available to sell in the Shop. Product sets group products for a season or celebration, so you do not need a second catalog for that.
- Keeping events for your products in one catalog stops event data being split, which Meta says helps build your audience; this is the same reason the match rate is not split.
- Ads from a brand-new catalog can take several weeks to reach full performance, so Meta recommends not creating a new catalog and running ads from one already used for ads.
- Only one catalog can be connected to your commerce account when you set up Shops, and the connected catalog cannot be switched later.
- If you already hold several catalogs with different products and no overlap, you can upload their feeds into one main catalog. Catalogs managed on Shopify can sync localised data and translations for certain markets into Commerce Manager.

Why the commerce-account rule matters `[I]`: the "cannot be switched" rule turns a convenience decision into a permanent one. If you set up Shops against a throwaway catalog, you lose either the Shop's link or the catalog's event history.

#### Commerce account, Commerce Merchant Settings and test shops (new)
A **commerce account** is the record that connects a Facebook Page, optional Instagram account and one catalog into a Shop. The business must own the Page, the catalog and the optional Instagram account before you create the commerce account in Commerce Manager `[M]`. A commerce account connects only to a catalog the same business owns `[M]`. Removing the catalog from the business deletes the commerce account `[M]`.

The **Commerce Merchant Settings (CMS) account** is created after the merchant-onboarding steps are complete; developers use it to fetch the Page ID, catalog ID and similar details `[M]`. A developer using Commerce Manager redirects receives the CMS ID in the redirect parameters; a seller finds it by logging into Commerce Manager and selecting the commerce account `[M]`. Partners that add commerce to a seller who already has an ads catalog should upgrade that catalog rather than create a new one, to avoid discrepancies, and must add any missing mandatory commerce fields `[M]`.

To try the flow without real data, create a test shop in Commerce Manager with Create a Test Shop; test accounts need no bank, routing, tax, payment or real catalog details to place test orders, and test orders appear in Commerce Manager where you can list, mark as shipped, refund and cancel them `[M]`.

#### Access you need for catalog work in the API (new)
- The `catalog_management` permission lets an app create, read, update and delete business-owned catalogs where the user is an admin `[M]`. Reading the Product Set Media Titles edge and the Product Catalog Apps and Software edge also requires it `[M]`, and so does the catalog integration used by commerce partners `[M]`.
- To use the Catalog API or Batch API you need the right Marketing API access level and must have accepted the catalog terms of service, which happens when you create your first catalog in Business Manager `[M]`.
- Video-template tools in Meta's ads server for AI-assistant connectors need access to the Product Video Creator and to Commerce Manager `[M]`.

Sources: F44, F45, F48, F52–F58, F60, F61, F74–F76, F78–F83, F85, F86, F99–F104, F137, F141, F218, F55, F56, F340, F102.

### 2.2 Creating a catalog and a product feed
**Module section:** [07 — Catalog and commerce, section 2.2](07-catalog-commerce.md) · **What changed:** new rules (country and language feeds, categories, API upload rules, quantity to sell), one number changed (category depth)

The module covers the fields, formats, replace versus update, the Batch API and localisation in outline. This update adds the detailed behaviour of country and language feeds, the category rules, extra API and upload rules, and what to do with stock quantities. Where a rule only repeats the module it is left out.

#### Required fields: where the pages differ (changed)
The module says the Help Centre lists nine fields as required for every product. The developer pages draw the line differently `[M]`:
- Shops requires `title`, `link`, `image_link`, `price`, `availability` and `condition`, plus category fields such as `size` for clothing and shoes.
- For a strong product experience Meta lists `id`, `title`, `description`, `availability`, `condition`, `price`, `link`, `image_link` and `brand`.
- Identifiers: one developer page says either `gtin` or `mpn`, plus `brand`, should be visible for each product; the Advantage+ catalog page says at least one of `gtin`, `mpn` or `brand` is enough (see 2.6). Treat the stricter reading as the safe one.
- If `identifier_exists` is omitted, Meta treats the product as having an identifier `[M]`. The module says to set it to `no` or `false` for products without one; this adds the reason: leaving it out means Meta then expects a GTIN or MPN.

What to do differently: build the feed to the nine-field list, because it satisfies every page. Two further rules the module lacks: add `rich_text_description` when a description is longer than 200 characters; and a blank or omitted `wa_compliance_category` neither stores nor clears that category `[M]`. The page found does not say how to clear a stored value, so a blank cell cannot be used for that.

Provide only values you can substantiate; leave a field out rather than invent one `[M]`. Preorder availability should be used only when your integration supports preorders, because setting `availability` alone does not switch on preorder processing `[M]`.

Sources: F176–F183, F148, F220, F190, F177, F336.

#### Two feed schemas for the status value (new)
The catalog `status` field accepts `active` or `archived` (module). The commerce-partner feed schema documents a different column, `product.productStatus` (CSV) or `productStatus` (JSON schema), that accepts only `active` or `inactive` `[M]`. These are two documented schemas for different integrations; do not copy a value from one into the other. To hide a product from one channel only, list that channel in `disabled_capabilities` (see 2.3) `[M]`.

Sources: F26, F27, F192, F88.

#### Product categories (changed and new)
**What it is.** A category tells Meta what kind of thing a product is. Two category fields exist: `google_product_category` (GPC, Google's public list) and `fb_product_category` (FPC, Meta's own list). Meta uses the category for three jobs: category-specific field requirements, ad performance, and, in the United States only, tax.

**Changed number.** The module says "ideally two to three levels deep". The developer pages now give minimums: `google_product_category` must be at least 2 levels deep, and `fb_product_category` at least 3 levels deep when a third level exists `[M]`. `google_product_category` must come from Meta's latest downloadable list of supported categories `[M]`. Adding a GPC to every product is recommended because it may improve ad performance `[M]`.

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

Sources: F140, F150, F151, F154–F175, F184, F185.

#### Country feeds and language feeds (new detail)
**What they are.** A **main feed** holds each product's default data. A [**country feed**](14-glossary.md#country-feed) is an extra feed that overrides certain main-feed fields, such as price, title and description, for viewers in one country. A [**language feed**](14-glossary.md#language-feed) does the same for viewers who use one language. A data feed may contain only one currency, so other currencies need a country or language feed `[M]`. After a base catalog exists, you can upload these feeds with alternate product data `[M]`. Separate per-country or per-language catalogs can be merged by importing their country and language information or by uploading country and language feeds `[M]`.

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

Sources: F35, F36, F47, F133–F136, F182, F198–F201, F256–F277, F275, F276, F260–F262.

#### Editing price, sale price and availability (added detail)
The module gives the price and sale-price rules. Meta's help page on updating availability and prices adds `[M]`:
- The fields you update in the data file are `availability`, `price`, `sale_price`, `sale_price_effective_date` and `status`. `availability` is required (`in stock` or `out of stock`); `price` is required and is a number, a space and a three-letter ISO 4217 currency code, with a full stop as decimal point and no currency symbol.
- A sale price must be lower than the full price or it will not be shown. Meta recommends also setting `sale_price_effective_date` so you control when the sale price applies; without it the sale price stays active until you remove it.
- **Removing a sale price with the Update setting:** set `sale_price` to 0 or empty and upload the file. Do not simply delete the whole `sale_price` column, because an update upload ignores fields that are missing from the file (as the module says) and the old sale price would stay `[M]`.
- Remove the sale price after a sale ends to avoid confusion in Commerce Manager. With a scheduled feed, saving the updated file on the hosting site updates the catalog at the next scheduled upload time; otherwise upload the file in Commerce Manager `[M]`.

Sources: F87, F89, F90, F186, F187, F278–F287.

#### Feed uploads and API rules (new)
**Choosing a route.** Meta describes three ways to set a feed up: a step-by-step guide, Commerce Manager or the Marketing API `[M]`. The Catalog API supports both scheduled feed uploads and one-time direct uploads `[M]`. Feed API uploads can be ad hoc or hourly, daily or weekly; official guidance is that hourly is an option, not a requirement `[M]`. For item-by-item changes through the Product Item node, update one item at a time only when volume is very low; high volume should use the Feed API or the Batch API `[M]`. Use the Batch API when you need to create or update product information more often than once an hour; otherwise use the Feed API `[M]`.

**Feed and product IDs.** A product ID can exist in only one product feed at a time, and a catalog can hold one or more feeds `[M]`. Store the product feed ID: it lets you check upload status and errors or change the schedule `[M]`. After an upload, take `feed_id` from the response, then query its upload sessions and errors to see whether it failed `[M]`. To add a schedule, pass the `schedule` parameter in a POST to the catalog's `product_feeds` edge `[M]`. With the Graph API use the Facebook product ID as the identifier `[M]`.

**Replace and update feeds.** A Replace Schedule refreshes the whole feed, and items missing from the file are deleted `[M]`. Schedule replace uploads outside working hours to avoid product-update lag `[M]`. Replace uploads for the same product must not overlap in time `[M]`. Update uploads cannot delete products but can create new ones `[M]` (the module's wording is that an update "adds and updates"; this confirms it and adds that creation is allowed, while a supplementary feed can only update existing items).

**Variants and `previous_id`.** When you add variants to an existing product, set `previous_id` to link each variant to the original product `[M]`. Without it, replacing a feed that has no variants with one that has variants removes the original item IDs from the catalog `[M]`; the module notes the same consequence for Advantage+ catalog ads.

**Batch API rules.** Fields updated through the Batch API must not also be in your feed, for consistency reasons `[M]`; for fast-selling products the scheduled feed should omit volatile fields such as inventory `[M]`. Batch updates are sent in the POST payload with no feed file or URL `[M]`. Because order inside a batch is not guaranteed, combine all updates for one product into one update `[M]`. Avoid creating new products through the Batch API; create them through the primary replace feed `[M]`. Chunking feeds and batch calls does not raise rate limits `[M]`. The older `/{catalog_id}/batch` endpoint, used only for product items, is unavailable in Marketing API v27 and later; migrate to `/items_batch` before upgrading `[M]`. The module's statement that no rate limit was found still stands.

**Partner platforms.** For partner integrations, Meta states the sync frequencies: non-volatile catalog fields need a full catalog sync at least every 24 hours and a delta sync (changes only) every hour `[M]`. Any item missing from a primary replace feed upload is deleted `[M]`. Commerce-partner integrations that use the generic feed files API need a partner integration with Meta and its `commerce_partner_integration_id` `[M]`. The `file` parameter is required and takes the uploaded file or a URL `[M]`. If `applies_to_all_products` is `true`, Meta ignores `applicable_products` and shows the profile for all products; in a shipping zone, `applies_to_entire_country` can replace a list of states `[M]`. The merchant settings API can set `merchant_status` to `externally_disabled` and reports a seller as set up when `shop_setup` equals `SETUP` `[M]`.

**Deep links.** Deep link data in your feed overrides deep link information Facebook collects from App Links metadata with its crawler `[M]`.

**CSV details.** In a CSV feed the first row must hold the field names in the same order as the values in every later row `[M]`. Meta points to CSV and TSV sample files on the catalog reference page `[M]`.

**Product-set enumerations for non-commerce catalogs.** For Media Titles product sets, `media_category` accepts only Movie, Music, TV Show or Other. For Apps and Software, `app_category` accepts Games, Productivity, Social, Entertainment, Education, Utilities, Lifestyle, Health & Fitness, Business or Other. `publication_category` accepts Article, Ebook, Audiobook, Blogpost, Book, Magazine, Newspaper, Report, Whitepaper, Journal, Newsletter or Other `[M]`. A product set with no filters contains every item in the catalog `[M]`.

**Catalog management tools.** In Meta's command-line and assistant-connector tools: a dataset must be connected to an ad account and/or a catalog before use; a catalog cannot be deleted while it has active feeds or ads referencing it; deleting a product feed also removes its products, except products that another data source also supplies; deleting a feed rule removes only the transformation rule, leaving the feed and products unchanged `[M]`. Product gallery and video inputs replace the full ordered selection, and the main image can only be added or replaced, not removed `[M]`. Video template modes include `add_library_asset`, `add_uploaded_asset` (PNG, JPEG or MP4 files), `apply_meta_template`, `preview` and `save` `[M]`.

Sources: F4, F20, F25, F26, F93–F98, F105, F108, F109, F110, F111–F115, F126–F131, F139, F142, F144–F146, F152, F153, F195, F196, F203, F204, F205, F213, F219, F221–F227, F244.

#### Quantity to sell and inventory (new)
**What it is.** **Quantity to sell** is the stock count you give Meta for a product, held in the `quantity_to_sell_on_facebook` field (see the field table in the module). It exists for Shops, where Meta needs to know how many units a buyer can order. Meta lists these ways to update inventory: the Commerce Manager screen, a scheduled or manual feed upload, the Feed API and the Batch API `[M]`. The Commerce Manager screen is suited to a small product set, testing and similar uses `[M]`. The catalog Batch API gives near real-time updates of fields and is mostly used for stock `[M]`.

**Why a threshold helps.** Stock levels in your warehouse and in the catalog are updated at different times, so a delay can let a shopper order the last unit twice (overselling). When a product is close to running out you can set its catalog quantity to zero as a cautious threshold `[M]`. Meta also recommends restocking regularly because out-of-stock products hurt user experience and brand perception `[M]`.

Worked example `[I]`: a feed refreshes hourly and a product sells about 6 units an hour in a busy hour. With 5 units left in the warehouse and a catalog that still says 5, up to 6 orders can arrive before the next refresh. Setting the catalog quantity to 0 when the warehouse shows 5 or fewer stops that, at the cost of selling the last units only on other channels.

For seller-initiated order cancellations, set `restock_items` in the cancellations API to restock the product `[M]`.

Sources: F22, F49–F51, F206, F211, F312, F313.

### 2.3 Catalog quality, diagnostics and review
**Module section:** [07 — Catalog and commerce, section 2.3](07-catalog-commerce.md) · **What changed:** new feature (per-product channel control, debug tool) and new API rules

The module explains the three levels of problems (feed, item, policy), the blocking issues and the review rules. This update adds how to read errors by severity in the API, a feed testing tool, the diagnostic fields for event matching, and the per-product channel switches that explain why a healthy product can still be missing from a surface.

#### Reading errors by severity and by route (added detail)
- A product with an upload error is rejected from the catalog, so every upload error must be fixed `[M]`. A product that violates Commerce Policies is marked rejected and cannot be tagged or purchased `[M]`. Products with issues or certain statuses may be hidden from ads, the Shop and product tags `[M]`.
- **Item errors.** For one item, errors appear under the Issues tab of that item in the Product Catalog Items section `[M]`. One Help Centre page calls the place where the specific issues are listed the Actions tab of the product's details `[M]`; the two pages name the tab differently, so look for the list of issues on the product's detail view rather than for one tab name.
- **API.** The `errors` field of the Product Item API lists the non-fatal errors for an item. To see item errors through the Product Search API, add `errors` to the requested fields and filter by error type or priority `[M]`. Set `error_priority` to `HIGH` to filter fatal feed errors `[M]`.
- **Polling.** To find issues and show them to sellers, poll the diagnostics API every hour `[M]`. This matches the module's statement that the `EVENT_SOURCE_ISSUES` type is updated daily and that per-session upload errors are in the Diagnostics view: the hourly poll is for upload and item issues, the daily type is for event-source issues `[I]`.
- **Silent failures.** Feed and batch uploads run asynchronously, so some items can fail without warning and must be checked regularly `[M]`.

#### The Product Feed Debug Tool (new)
The Product Feed Debug Tool lets you paste a product feed and check it for errors and warnings `[M]`. Use it before scheduling a new feed, because a fatal feed-level error can block the whole file `[I]`.

#### Diagnosing event matching: `event_stats` and `da_checks` (new)
The catalog signals quality guide names two fields, `event_stats` and `da_checks`, that can diagnose which content IDs fail to match `[M]`. The module explains the match rate and bands in 2.4; these fields are the API route to the list of failing IDs behind a low rate. Required parameters must be sent with each Pixel event so that a match can be made in the catalog to create a product audience `[M]`. Disconnecting an event source stops its signals from being matched against catalog products `[M]`, so a catalog that suddenly shows no matches should be checked for a disconnected source first `[I]`.

#### Which surface shows a product: capabilities (new)
**What it is.** A **capability** is a switch that says which surface may use a product. Meta states that all catalog products have the capabilities of the channels the seller is onboarded to, unless overridden `[M]`. If a seller is onboarded to Shops, its products have `mini_shops` as the default capability, so they show in Shops `[M]`.

**Where you change it.** The `disabled_capabilities` feed field hides individual products from Shops, Marketplace, Instagram product tagging and Advantage+ catalog ads; the value for Advantage+ catalog ads is `da` `[M]`. The pages found give only these two values (`mini_shops` and `da`) and do not list the values for Marketplace or Instagram tagging.

**Decision it drives.** Use it for a product that should sell in Shops but not be advertised (for example a product that fails ad policy but is fine for Shops), instead of archiving it `[I]`.

#### Specific statuses and limits (new)
- **Not eligible for Shops** means the product lacks a required element, such as complete product data, for Shops `[M]`.
- A failed Shops India check is a warning, but diagnostics can report it as an issue to fix `[M]`.
- The product category field applies only to ecommerce products, not to other catalog inventory types `[M]`.
- Discontinued products: the module notes the `visibility` value `staging`; the commerce-platform page on quantity to sell repeats the advice (set `visibility` to `staging` instead of deleting), so the module's doubt that `visibility` is stale remains unresolved `[M]`.
- Restock out-of-stock products regularly (see quantity to sell in 2.2) `[M]`.

Sources: F1, F18, F19, F207–F210, F212, F228, F234, F247, F248, F254, F307–F310, F312, F315, F322, F323, F338, F339.

### 2.6 Advantage+ catalog ads
**Module section:** [07 — Catalog and commerce, section 2.6](07-catalog-commerce.md) · **What changed:** number changed (minimum image size), new rules for Threads and Instagram delivery

The module covers product choice, objectives, audiences, formats and placements. This update adds one number that conflicts with the module's image rule, the detailed Threads limits (the module only says image and carousel), Instagram delivery limits for Facebook Feed ads, and several API settings.

#### Image size for catalog ads (changed)
The module's field table gives `image_link` as JPEG or PNG, at least 500 × 500 pixels. For Advantage+ catalog ads the developer page says product feed images must be at least 600 pixels in width and height `[M]`. A product image too small for Instagram creates no error, but Instagram does not deliver the ad with it `[M]`. Both numbers are true: 500 is the feed's acceptance size and 600 is the size at which Advantage+ catalog ads can use the image `[I]`. What to do differently: supply images of at least 600 × 600 pixels, because an image between 500 and 600 passes the feed check yet can silently lose Instagram delivery.

Non-square images are cropped when displayed `[M]`. The module says Instagram Stories catalog ads are cropped to 1:1 whatever the original size; Meta's guides also say that Facebook image ads with flexible aspect ratio off center-crop 1:1 or 4:5 images to 1.91:1 `[M]`. With the adapt-to-placement opt-in, 9:16 and 4:5 catalog images are used as full-screen images in supported placements `[M]`.

Sources: F30, F33, F294, F347, F349.

#### How a product is chosen from a group (new)
When products are grouped by `item_group_id`, Meta selects one item from the group based on the Pixel or app signal `[M]`. This is why the content ID must match, and why a variant-level ID in the events lets the ad show the exact size or colour the person looked at `[I]`. Create product sets containing only products relevant to the ad `[M]`. For the content ID, identifier and 100-character rules, the module already applies.

Sources: F332, F334.

#### Instagram delivery of Facebook Feed catalog ads (new)
An Advantage+ catalog ad built for Facebook Feed can also be delivered on Instagram. Two limits apply `[M]`:
- Even if the ad uses certain features, it is delivered on Instagram, but creative tools, overlays and fixed cards do not appear there.
- The ad is not delivered on Instagram Stories if it contains map cards, videos from the catalog, category cards or collections, or if it has the `STORE_VISITS` objective.

Other Instagram limits `[M]`: likes and comments on Advantage+ catalog ad posts on Instagram cannot be retrieved; the Instagram post URL is not available for creatives that use `template_data` in `object_story_spec`; previewing with `additional_image_index` requires passing the whole `object_story_spec` to `/generatepreviews`. A template creative for catalog or travel ads is built by setting `template_data` under `object_story_spec` `[M]`.

Decision it drives: if your reporting or social proof depends on Instagram post engagement, catalog ads cannot supply it, so measure through the ad's own results `[I]`.

Sources: F342–F346, F348, F343.

#### Catalog ads on Threads (more detail)
The module says Advantage+ catalog ads reached Threads in October 2025 with image and image-carousel formats only. The developer page gives the complete rules `[M]`. As of December 2026 these are described as current limits, with no end date stated.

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

Sources: F32, F350–F363.

#### Call to action, product-set targeting and media options (new)
- If `call_to_action` is not provided, a Learn More button is created by default and links to the product URL; if you set one, it must be a call-to-action type compatible with Advantage+ catalog ads `[M]`.
- To promote products from a product set, set `product_set_id` in `promoted_object` at the ad set level `[M]`.
- Opting in to `media_type_automation` displays catalog videos together with images in supported placements `[M]`.
- Collection ad cover media defaults to an Advantage catalog video unless you set a custom image or video. With the default, Meta generates a personalised catalog video for each person who sees the ad `[M]`.
- Advantage+ catalog ads accept video creatives, such as branded or customer-demonstration videos, not only static images `[M]`. Instagram in-stream video ads stopped being available after 21 March 2022 `[M]`.
- `disabled_capabilities` with the value `da` removes a product from Advantage+ catalog ads (see 2.3) `[M]`.

#### Retargeting for automotive inventory ads (new)
Page events for retargeting apply only to Automotive Inventory Ads with an on-Facebook destination `[M]`. The documentation's example audience covers the last 30 days with a retention window of 2,592,000 seconds `[M]`. Check: 30 days × 24 hours × 3,600 seconds = 2,592,000 seconds `[I]`.

Sources: F31, F317, F319, F34, F338, F364–F369, F367, F368.

### 2.7 Catalog creative tools
**Module section:** [07 — Catalog and commerce, section 2.7](07-catalog-commerce.md) · **What changed:** new API rules for image templates and Advantage+ creative for catalog; new Instant Experiences rules; one number added (minimum size for extra images)

The module already explains dynamic overlays, frames, image templates, cropping, product video and product extensions. This supplement adds the developer-side rules that the module leaves out, and the few numbers it lacks.

#### Extra product images and the template setting that delivers them
**What it is.** A catalog item has one main image and may carry extra images. In a feed the main image is the `image_link` column; the extra ones go in `additional_image_link` (in the API the same data appears as `image_url` and `additional_image_urls`). The default image of an ad comes from the main image, and other images are taken from the extra ones `[M]`.

**Why it matters.** Extra images are not shown just because they exist. They are delivered only when the ad template creative sets `additional_image_index`, a number saying which extra image to use `[M]`. If you set it, the creative that results must be at least 600 pixels wide and 600 pixels high `[M]`. The module gives the minimum for the main image (500 × 500 px) but no minimum for extra images used this way.

**How many extra images.** The module says the Meta pages disagree (10, 20 or 50). Two more pages now repeat the first two figures: a commerce-platform best-practice page says up to 10 extra images with `additional_image_link`, and the articles and publications reference says up to 20 additional image URLs `[M]`. The figures are still not reconciled (see "What is not known"). Do not assume 50 until a page states it for your catalog type.

**Decision it drives.** If you want a template or ad to use the second or third photo of a product (a back view, a detail shot), supply the images at 600 × 600 px or larger and set the index in the ad template.

**Common mistake.** Adding extra images to the feed and expecting them to appear without setting `additional_image_index`.

#### Media uploads, previews and the Media tab
- **Upload limits.** A Meta page about catalog creation through its Ads connector (an MCP server, a tool interface that lets an AI assistant call Meta's ad tools) states that catalog media uploads accept images up to 30 MiB and videos up to 500 MiB, and that no ad account is needed `[M]`. These sizes are far above the module's feed limits (8 MB for `image_link`, 200 MB for product video). The page does not say whether the larger limits apply to the feed fields; treat them as limits of that upload tool only `[I]`.
- **Previews.** An existing ad can be previewed by passing an `ad_format` option together with the ad or ad creative ID to the Ad Previews API; catalog creatives are previewed the same way `[M]`.
- **Media tab.** In Commerce Manager the product's Media tab shows the product's images and videos `[M]`.
- **Hero image or video.** In Ads Manager, under Advantage+ creative, clicking "add catalog items" adds a hero image or video to a catalog ad (Meta announcement of 7 May 2024) `[M]`. The same announcement says Advantage+ creative optimisations for video ads on Reels or the mobile apps use a 9:16 (tall) ratio when visual touch-ups are used, and that text overlay on ad images offers about twelve popular fonts `[M]`. These are 2024 statements about Advantage+ creative generally; the module's catalog sections do not say whether the font choice applies to catalog dynamic overlays.

Sources: F378, F383, F385–F389, F406, F419–F421, F388.

#### Image templates in the Marketing API: access and previews
The module says there is no API call to create or list templates, and that a replacement creative must carry the template ID again. Both points are confirmed `[M]`. The pages add these rules.

1. **Who can use it.** Image templates exist only for businesses that have a product catalog, and Meta must enable them for the business that owns the catalog. If they are not enabled, the write request is rejected; the page describes the feature as having limited availability `[M]`.
2. **What the value must be.** `image_template_id` is the numeric string ID of a saved template that belongs to the catalog powering the ad. The caller must have access to the catalog that owns the template, otherwise the write is rejected `[M]`.
3. **What you can do.** You can attach an existing saved template to a creative or remove it. You cannot create, edit, delete or list templates through the API; that is done in Commerce Manager `[M]`.
4. **Reading it back.** A creative that has no template returns `product_media_metadata_spec` without an `image_template_id` field. A request to `GET /AD_ID/previews` shows the linked template with no extra parameter `[M]`.
5. **Previewing a template before the ad exists.** `generatepreviews` renders only the creative spec you send, so to see a template you must include `image_template_id` in that spec `[M]`.

Worked example `[I]`: you copy a live creative to change its headline. Creatives cannot be edited, so the copy is a new creative. If the copy omits `image_template_id`, the new ad runs without the template; preview shows the plain product image. Add the ID to the new spec and the preview shows the template again.

**Common mistakes.** Sending a template ID from another catalog; calling the API from a business Meta has not enabled; previewing with `generatepreviews` and leaving the ID out.

Sources: F390–F401, F394–F397.

#### Advantage+ creative for catalog in the API
**What it is.** Advantage+ creative for catalog is the API route to catalog ads whose layout Meta fills from a product set. Before using it, complete steps 1 and 2 of the Advantage+ catalog ads setup `[M]`. A call must contain three objects: `product_set_id` (which products), `template_data` (the card layout) and `asset_feed_spec` (the assets and text options) `[M]`. `template_data` has required fields, including `multi_share_end_card` (whether the final card of a carousel shows the end card), `link` and `call_to_action` `[M]`.

**Instagram Stories.** `showcase_card_display` can be set to `NONE` instead of `AUTO`; the Stories ad then shows the 9:16 image of the first product `[M]`. The module says Stories ads built from catalog ads are cropped to 1:1 whatever the size; this setting is the documented way to ask for the tall image `[I]`.

**Fields that cannot be sent together.** Because a template reads catalog fields, some pairs are mutually exclusive `[M]`:

| Do not combine | Why it matters |
|---|---|
| `product.price` with `product.current_price` | Two price fields for one slot |
| `product.description` with `product.short_description` | Two description fields |
| two or more of `hotel.base_price`, `hotel.sale_price`, `hotel.total_price` | Hotel price slot |
| `vehicle.price` with `vehicle.sale_price` | Vehicle price slot |
| `vehicle_offer.amount` with `vehicle_offer.price` | Offer price slot |

Sources: F402–F405, F531.

#### Instant Experiences for catalog ads
**What it is.** An Instant Experience (the module's "full-screen" collection layout) is a full-screen page that opens inside the app when a person taps an ad. Collection ads use one. This section is the developer rule set for creating and attaching one `[M]`.

- **Permissions.** Creating and managing them needs the `pages_manage_ads` permission and the ability to perform the `ADVERTISE` task on the Facebook Page `[M]`.
- **Dialog.** The Instant Experiences dialog (the pop-up builder) creates one only if the logged-in user has the needed permissions. To avoid errors the user must belong to the business and have create-ads permission for the Page `[M]`. `page_id` is required and links the experience to a Page; `canvas_id` is optional and used to edit an existing experience; `canvas_id` is required for the preview dialog `[M]`.
- **Attaching.** The ad creative for an Instant Experience uses the existing experience's `CANVAS-LINK` `[M]`.
- **Placements.** Ads that use Instant Experiences cannot run on Facebook Stories. On Instagram they are available for Feed and Stories, and if Stories is chosen it should be the only placement `[M]`. The API has only limited availability for Instagram `[M]`.

**Decision it drives.** Whether your developer or agency account has the Page task and permission before you start; without them the dialog does not create the experience `[M]`.

Sources: F407–F418.

### 2.8 Shops and the move to website checkout
**Module section:** [07 — Catalog and commerce, section 2.8](07-catalog-commerce.md) · **What changed:** new inventory, quantity-to-sell and partner-integration rules; one rule the module states loosely is now precise

The module explains what changed in September 2025 (checkout moved to the seller's website). This supplement adds the rules for the item data and the partner software that feeds a shop.

**A warning about dates.** Several pages below describe onsite checkout (purchase completed on Facebook or Instagram), order acknowledgement and cancellation. The module's section 3.4 records that checkout moved to the seller's site as of September 2025 and that trade press reported Commerce Order Management endpoints blocked at API v26.0. None of the pages below states a date or says which rules still apply after that move; a separate page states that the September 2025 change affects checkout on Facebook and Instagram, management of the post-purchase experience in Commerce Manager (discontinued), the conversion locations and events for Shops ads, and checkout-related ads reporting (no longer applicable) [M] ([source](https://www.facebook.com/business/help/1314349509894768)), but it does not say which of the individual rules below still apply. Read them as the rules of the interface that the developer pages document, and check each against your account before relying on it `[I]`.

#### Quantity to sell
**What it is.** [**Quantity to sell**](14-glossary.md#quantity-to-sell) is the number of units of a product that Meta may sell for you. In plain words, it is the stock figure you give Meta. Precisely, it is the `quantity_to_sell_on_facebook` field, a whole number, that replaces the older `inventory` field. The old name is being deprecated and will still be supported in the near term `[M]`.

**Why the system behaves this way.** Meta keeps its own copy of the stock figure (a cache) so it can stop showing a product when it runs out. Every time you send a value, the value you send overwrites the cached one, so your figure is the source of truth `[M]`. Meta also subtracts orders you have not yet acknowledged, so the number it shows buyers is lower than the number you sent while orders wait `[M]`.

**Formula.** Available inventory = inventory you provided − orders not yet acknowledged `[M]`. After you acknowledge an order, you get a 30-minute buffer before the order is removed from the counter, so you can send an updated stock figure `[M]`. Worked example `[I]`: you send 10; two orders of 1 and 2 units wait for acknowledgement. Buyers see 10 − 3 = 7. You acknowledge them and, within 30 minutes, send the new figure from your warehouse (7). If you do not, Meta stops counting them after the buffer and the figure goes back to your last upload, 10, which may be too high.

**Rules for which products need it.**
- `quantity_to_sell_on_facebook` should be added only for products sold through checkout on Marketplace or Instagram Shopping, and matters only for Shops on Facebook and Instagram `[M]`.
- A product without quantity to sell set up cannot be tagged or purchased on Facebook Shop or Instagram Shopping, and does not appear on checkout surfaces. It can still be used in Advantage+ catalog ads without checkout `[M]`. This is new: the module says only that omitting the field is a mistake.
- Businesses that use onsite checkout should provide it, and must also provide a Google or Facebook product category `[M]`.
- The `availability` and `quantity_to_sell_on_facebook` fields must be filled according to an agreed strategy (for example, which one wins when they disagree); the page does not give the strategy `[M]`. The fields `id`, `title`, `description`, `price`, `quantity_to_sell_on_facebook`, `link` and `image_link` should all be visible in the catalog `[M]`.
- When a buyer cancels, units go back to inventory automatically `[M]`. If a buyer lands on an out-of-stock product, Meta tries to show an in-stock variant, based on variant inventory values `[M]`.

**Limits of the system.** Commerce Platform does not support synchronous inventory management: stock is not updated at the same instant as a purchase, and Meta does not support atomic purchases (purchase and stock decrease as one step). Overselling can therefore happen when the same stock is shared across channels `[M]`. Two protections follow: keep the quantity you give Facebook and Instagram separate from stock used for other channels such as your website `[M]`; and if an order arrives when inventory is 0, the platform should acknowledge it and allow negative inventory so the seller can act, or, if the platform does not support negative inventory, send a `cancel_order` request `[M]`.

**How often to update.** For slow-selling products, a scheduled feed (daily or hourly) with all fields including quantity to sell is the simple approach. For fast-selling products, use the Real-Time Batch API when stock changes or at a fixed interval `[M]`. A partner integration must get inventory and price updates to Meta at least every 15 minutes `[M]`. The module says a scheduled fetch cannot run more often than hourly, so the 15-minute rule can only be met through the Batch API or a platform sync `[I]`. The Catalog Batch API suits catalogs of millions of items with quickly changing stock because one request can create, update and delete many items; recommended for frequent changes such as inventory or price to help prevent overselling `[M]`.

**Which ID to use.** With the Batch API, use your own `retailer_id` as the product identifier. Graph API product updates take the Facebook product ID, while Items Batch API updates take your retailer ID `[M]`. Worked example `[I]`: your SKU is `tee-S-red`, Meta's own ID for the row is a long number; a Graph call to change stock uses the number, a batch call uses `tee-S-red`.

#### Partner and platform integration rules
- Platform partners (software that connects many sellers to Meta) must upload all of a seller's products to Facebook to help build shops `[M]`.
- Uninstalling the integration (the page calls it MBE and does not expand the abbreviation) disconnects the platform from the seller's account and removes the platform's permission to manage it, but does not change the seller's commerce account details `[M]`.
- Fatal ingestion errors should be monitored and fixed by the integration, because sellers can fix them only to a limited extent `[M]`.
- A catalog is linked to an onsite shop when the `cta` field of `commerce_merchant_settings` equals `ONSITE_CHECKOUT` `[M]`.
- `checkout_config` can be used only by merchants that already have a partner integration; it requires a `checkout_url` pointing to the merchant's checkout page and a `country_code` saying which country the config applies to `[M]`. This adds the country condition to the module's single checkout URL; the module says multi-country checkout is not supported `[M]`.
- `native_commerce` marks a product eligible for Direct Checkout when set to Yes, true or 1, ineligible when No, false or 0; if omitted on creation the product is not marked eligible `[M]`.
- For a localised catalog (one catalog with prices for several countries), the main feed must use US as default country and USD as main currency, or checkout fails `[M]`. A localised catalog can restrict Instagram shopping tags to countries that have pricing in the catalog; the catalog used for shopping posts is changed in the Instagram app under Settings, then Shopping `[M]`.
- Sellers must be added to an allow list by a Facebook representative before they can apply for Instagram Shopping with Checkout `[M]`.
- To pass review, the catalog must have products and at least one product with an inventory count above 0 `[M]`.
- Onsite checkout on Facebook or Instagram is unavailable for Pages in unsupported regions (error `PAGE_ADDRESS_NOT_SUPPORTED_FOR_SHOPS_ONSITE`) `[M]`.
- In the old Shops API, the `onsite_commerce_merchant` field is returned only for shops configured for onsite checkout; a shop not configured returns only `id` `[M]`.

#### Finding affected products
Commerce Manager's status filter lists Not eligible, Not approved, Hidden, Hidden in Shops and Not eligible for Shops, so you can find the affected products `[M]`.

**Decision it drives.** Which stock figure you send, how often, and whether your platform partner meets the 15-minute rule.

**Common mistakes.** Sharing one stock count across the website and Meta; not updating after the 30-minute buffer; sending the Facebook ID in a batch call (needs the retailer ID); setting a default country other than US for a localised catalog.

Sources: F427–F430, F432–F443, F445, F448–F450, F452–F466, F467, F469–F476, F482, F483, F520, F568, F569, F570.

### 2.9 Collaborative ads
**Module section:** [07 — Catalog and commerce, section 2.9](07-catalog-commerce.md) · **What changed:** one added cause of a low match rate; one added source of confusion

Almost everything the new sources say here matches the module: shared catalog segments, Awareness, Traffic or Sales objectives, the retailer's Pixel, the brand's aggregated view with no access to the retailer's Events Manager, the expected "event information unavailable" message, and a 95% match-rate target `[M]`.

**New: another cause of a low match rate.** Besides group IDs sent instead of variant IDs, a low rate can be caused by events sent for products that are not in the shared catalog segment `[M]`. Worked example `[I]`: the retailer's site sends 1,000 Purchase events; 150 are for products the retailer did not put in the segment shared with you. Even with perfect IDs, at most 850 of 1,000 match, a rate of 85%, below the 95% target. The fix is a wider segment or event filtering by the retailer, not a feed change on your side.

**IDs.** In the retailer's tracking, `content_type` must be `product` `[M]`; the module covers this.

Sources: F487–F493, F565.

### 2.10 Promotions and offers
**Module section:** [07 — Catalog and commerce, section 2.10](07-catalog-commerce.md) · **What changed:** new partner-integration rules (the offers integration); new calculation, refund and ID rules

The module describes the shopper-facing feature and the Offers API fields. This supplement adds the partner side.

#### The offers integration
**What it is.** The [**offers integration**](14-glossary.md#offers-integration) is the way a platform partner (a store-building software company) sends sellers' discounts to Meta so they show on Meta's shopping surfaces. Which method applies depends on who holds the master list of offers `[M]`:
- If the partner is **not** the source of truth, it must show sellers a Commerce Manager redirect link to sync standard offers to Meta `[M]`.
- If the partner **is** the source of truth, it must use the Offers API to set up recurring syncs of seller offers `[M]`. This is currently a gated capability: interested partners must contact their Meta representative `[M]`.
- Meta recommends against using Commerce Manager offer creation as a long-term way to keep offers in sync, and says partners should prioritise the offer types most sellers use `[M]`.

**Types of offer.** Besides Meta-funded offers, supported seller-funded offers are: allocated to individual items, allocated across items, free shipping, and Buy X Get Y `[M]`. Promotion offers can apply to the whole shop, to specific collections, or to selected products, and can require a minimum spend or a quantity or use tiers `[M]`. Order-level offers (a discount on the whole basket) and Buy X Get Y are gated and must be requested explicitly, after order-processing workflows support them `[M]`.

**Visibility.** An offer with `application_type` `SALE` or `AUTOMATIC_AT_CHECKOUT` is visible to all buyers and shown automatically. An offer with a coupon code should use `BUYER_APPLIED`; by default these are not displayed on shopping surfaces `[M]`. A secret code offer must be typed in manually at checkout `[M]`. The feed type for the generic feed files API is listed there as `PROMOTIONS` (see section 2.12); the module names the Offers API feed type `OFFER`. The pages do not say whether these are the same feed under two names `[I]`.

#### How a discount is calculated and recorded
- **Item-level offers:** total discount on a line item = quantity × per-item discount `[M]`. Worked example (Meta's): 5 USD per item on 3 units gives an `applied_amount` of 15 USD `[M]`. With 4 units the amount is 20 USD `[I]`.
- **Order-level offers** are spread across line items and units, not applied to one unit; at fulfilment and at cancellation the amount on a line item is split into sub-allocations `[M]`. The pages do not give the spreading method.
- Item-level offers are not currently recorded as explicit allocations `[M]`.
- **Refunds** accept a refund amount input only for orders with order-level offers; quantity-based refund inputs are not supported `[M]`. A refund amount entered on an order is passed through as the pre-tax refund and is not changed by order-level discounts `[M]`.
- **Promotion details on an order** are static: they show the offers applied when the order was created `[M]`.
- **Who pays.** At fulfilment, Meta pays the seller separately for the discount value of a Meta-funded offer `[M]`.

#### Identifier changes
Once the Buy X Get Y capability is added, sending the `retailer_id` parameter makes the request fail; the field should no longer be provided in order-management calls. Calls for line items with Buy X Get Y offers must pass `item_id` instead `[M]`. Applied discount allocations still link back to the seller's original offer through `retailer_id` `[M]`.

**Decision it drives.** Whether you must use the Offers API or the redirect link, and whether your order system can split order-level discounts.

**Common mistakes.** Using `BUYER_APPLIED` and expecting the offer to show automatically; sending `retailer_id` in order calls after enabling Buy X Get Y; keeping Commerce Manager creation as the permanent sync method.

Sources: F431, F468, F484–F486, F494, F495, F497–F515, F571.

### 2.11 Travel, automotive and real estate catalog ads
**Module section:** [07 — Catalog and commerce, section 2.11](07-catalog-commerce.md) · **What changed:** new automotive detail (the module had only an overview); new hotel migration steps; one date now stated more firmly

The module says no field specifications for these verticals were found. The new sources supply automotive setup rules and more hotel-migration detail; travel fields and real estate remain uncovered.

#### Hotel catalog migration
The module gives the schedule (9 July 2026, 10 August 2026, 10 February 2027) and says it is not confirmed that the first two milestones happened. The migration guide adds the following `[M]`:
- It applies only to people who manage hotel catalogs through the API.
- From 9 July 2026 all new hotel catalogs are created on the enhanced catalog infrastructure, and legacy hotel catalog creation is blocked once that infrastructure is enabled on that date. All migrations must be complete by 10 February 2027, after which legacy catalog management is blocked. The guide states both dates as facts; no later page confirms that they were carried out as scheduled.
- **What you must check.** Creative templates must be validated against the new catalog; field references such as `hotel.name` stay the same. Pixel and Conversions API event names and parameters for hotel events do not change.
- **How to start.** The Developers portal shows an "Action required" card titled "Migrate your hotel catalogs to new asset IDs" when eligible hotel catalogs exist. "Download mappings" produces a CSV named `hotel_asset_id_mapping.csv` for the selected catalogs; it lists how old IDs map to new ones `[I]`.

**Decision it drives.** If you manage hotel catalogs in the API, download the mapping, validate templates and move before 10 February 2027.

#### Automotive ads
**Prerequisites.** A Facebook Page and an ad account; a catalog, a product set and vehicle events set up before you follow the guide `[M]`. Updating a catalog requires the `business_management` permission `[M]`.

**Campaign settings.** The campaign objective must be `PRODUCT_CATALOG_SALES` (the API's name for the catalog sales objective; the module's Ads Manager wording is "Sales") `[M]`. To send inventory ads to an on-Facebook destination, set `destination_type=FACEBOOK` in the ad set `[M]`. Automotive ads do not accept inline dynamic audience targeting in the ad set; create the audience first `[M]`. An ad can show one product or a carousel of several `[M]`.

**The catalog.** Create an automotive (Vehicles) catalog in Commerce Manager using a supported format and the fields for your use case; each advertised vehicle needs all required fields `[M]`. You can use one feed for all vehicles or several, each covering one dealership or region `[M]`. To debug a feed, choose Vehicles in the catalog drop-down of the Product Feed Debug Tool `[M]`. The module's table lists "one feed or one per vehicle group"; this adds the dealership and region examples.

**Pixel and the catalog.** A pixel is associated with the catalog in Meta Business Suite, Product Catalogs, Settings, Associate Sources `[M]`; another page gives the path Business Settings, Data Source and Catalogs, select the catalog, Associate Sources, to link the pixel and app `[M]`.

**Automotive model ads.** These need only one product feed; follow Meta's recommended feed guidelines `[M]`. Correct Pixel setup matters because the machine learning relies on pixel visitor-to-product interaction data `[M]`.

**Automotive offer ads and events.** A vehicle models and offers catalog holds information about offers, vehicles and the markets where each offer is valid `[M]`. Only four standard pixel events are available for offer ads: ViewContent, Search, AddToWishlist and Lead; place Search on offer search and search-result pages `[M]`. After the feed uploads, you may create product sets to filter offers further; the `content_ids` values must match `vehicle_offer_id` values in the offers feed `[M]`.

**Other verticals.** If your catalog is for travel, automotive, streaming media, professional services or other verticals, edit the relevant fields for those products instead of the retail fields `[M]`.

**Common mistakes.** Sending retail fields to a vehicle catalog; sending `content_ids` that are not offer IDs; expecting the Purchase event in offer ads.

Sources: F517–F519, F522–F530, F532–F550, F579.

### 2.12 Ratings, reviews and content feeds
**Module section:** [07 — Catalog and commerce, section 2.8 and 2.2](07-catalog-commerce.md) · **What changed:** new feature (review feed and other generic feeds); new catalog types and rules for articles, apps and media titles

The module mentions only that ratings and reviews exist for shops in the United States, Taiwan and Korea. It has no section on how reviews are sent.

#### Generic feed types
The generic feed files API accepts a required `feed_type` that must be one of `PROMOTIONS`, `PRODUCT_RATINGS_AND_REVIEWS`, `SHIPPING_PROFILES` or `NAVIGATION_MENU` `[M]`. Ratings and reviews currently work only in the United States, Taiwan and Korea, and the country that counts is the one chosen when the Meta shop was created `[M]`; the module gives the countries but not that condition.
- **Shipping profiles.** `shipping_profile_id` is required and should be generated deterministically by the platform, equal to the product's retailer ID `[M]`.
- **SKUs.** Send the product item's retailer ID in the SKUs field, because SKU matching is planned and will be more accurate `[M]`.
- **`retailerID`** is optional and must match the item's ID field in the product feed `[M]`.

#### The review feed
**What it is.** A [**review feed**](14-glossary.md#review-feed) is a file in which a platform or seller sends customer product reviews to Meta so they can show on the shop. In plain words, it is your product reviews as data. Precisely, it is sent as JSON with the fields described in the schema; a CSV schema also exists `[M]`.
- `content` (review text) is required, must be a non-empty string, and emojis must be UTF-8 encoded `[M]`.
- `store.name` is required and holds the name of the store the review feed is for `[M]`.
- `incentivized` is a required true/false field saying whether the review came from a merchant's incentivised promotion (for example, a discount in exchange for a review) `[M]`.
- Worked example `[I]`: a review of "Great fit 👍" is valid if encoded as UTF-8; an empty string is rejected; a row without `incentivized` is incomplete.

**Decision it drives.** Whether your review app exports the flag for incentivised reviews, which a plain export may not carry `[I]`.

#### Articles, publications, apps, media titles and other verticals
- New catalog vertical values include `media_titles`, `apps_and_software`, `articles_and_publications`, `services` and `activities`; the list on the page is partial `[M]`.
- **Articles and publications.** Needs the `catalog_management` permission on the app. Items can be created by product feed, the Items Batch API or the catalog edge. A product-set edge lists ebooks, audiobooks, magazines, newspapers and other written items `[M]`. In product-set filters, `publication_category` accepts only Article, Ebook, Audiobook, Blogpost, Book, Magazine, Newspaper, Report, Whitepaper, Journal, Newsletter or Other, and `date_published` must be written YYYY-MM-DD `[M]`.
- **Media titles.** The `release_date` filter must be YYYY-MM-DD, and Product Set Media Titles cannot be created on the product-set-edge node; use the Product Set node `[M]`.
- **Apps and software.** An item requires `retailer_id`, `name`, `description`, `image_url` and `url`; every other field is optional `[M]`.
- **Supplementary feeds.** Content IDs must match exactly between the supplementary feed and its linked main feed `[M]`. The module says such a feed only updates existing items; this adds the exact-match rule.

Sources: F384, F379, F481, F478–F480, F516, F551–F563.

### 2.13 Value optimisation for profit in catalogs
**Module section:** [07 — Catalog and commerce, section 2.4](07-catalog-commerce.md) and [04 — Bidding and budget, section 2.3](04-bidding-budget.md) · **What changed:** new feature (not in the module)

**What it is.** [**Value optimisation for profit**](14-glossary.md#value-optimisation-for-profit) means telling Meta how much profit each product makes so that delivery aims at profit, not at revenue. In plain words, it steers ads to buyers who choose your high-margin items. Precisely, you set a profit value per product in the catalog feed, and Meta sums the profit of the products in each purchase `[M]`. Ordinary value optimisation (module 04) uses the purchase value the Pixel sends; this variant replaces that value with catalog profit.

**Requirements.**
- The method requires Advantage+ catalog ads at the ad level `[M]`.
- Meta recommends a catalog match rate above 90 percent. If the rate is lower, some purchases resolve to no catalog item and their profit is not counted `[M]`. The module defines the match rate in section 2.4 (matched events ÷ total events).
- Where purchases have several units of a product, use `contents` (item IDs with quantity) instead of `content_ids` `[M]`.
- Do not send `net_revenue` with these events, because a `net_revenue` value overrides the catalog profit values `[M]`.

**The field.** `estimated_margin` is a number followed by a three-letter ISO 4217 currency code, for example `12.00 USD`. It need not be a real money value: an obfuscated or indexed value is allowed if relative profit between products is preserved `[M]`. Worked example `[I]`: product A earns 12.00 USD and B earns 5.00 USD. A purchase of two A and one B has profit 2 × 12 + 5 = 29 USD. Sending 60 and 25 (index) keeps the 12 : 5 ratio and gives the same relative profit.

**What a low match rate does.** Suppose a purchase has three items and one item's ID does not match the catalog. Meta counts the two matched items only `[I]`; if the unmatched one was the high-margin item, profit is understated for that order.

**Pixel and catalog link.** Link the pixel and app to the catalog in Business Settings, Data Source and Catalogs: select the catalog and click Associate Sources `[M]`.

**Decision it drives.** Whether you can maintain a trustworthy margin per product, and whether your match rate is above 90 percent before turning it on.

**Common mistakes.** Sending `net_revenue` as well; using `content_ids` with multi-unit orders; sending margin without a currency code.

Sources: F564, F572–F579.

### 2.2 Creating a catalog and a product feed (continued: field limits, API limits, update rules)
**Module section:** [07 — Catalog and commerce, section 2.2](07-catalog-commerce.md) · **What changed:** more field rules, two limits that settle questions the module left open, new API and upload rules

The module lists the fields and notes that the pages disagree on a few limits. This section adds the exact value rules the developer pages give, resolves some of those open limits, and covers API behaviour the module does not mention. Rules the module already states (nine required fields, 5,000 internal labels, the 5 MB line limit, 56 days in Shops) are not repeated.

#### Limits the module left open (changed)
The module's "What is not known" list says the number of additional images, the unit of the `rich_text_description` limit and the allowed `availability` and `condition` values were unclear. The developer field reference now gives these `[M]`:
- **Additional images:** up to 50 additional image URLs per item, separated by commas or spaces. The main image must be a JPEG or PNG of at least 500 x 500 pixels and under 8 MB.
- **`rich_text_description`:** the limit is 9,999 bytes after sanitising, counting markup and entities (so it is bytes, not characters). HTML that cannot be parsed, has no body or is too large after sanitising is rejected with an error. The sanitiser removes `aside`, `img`, `hr`, `meta`, `script` and `style` elements and warns you.
- **`availability`:** `in stock`, `out of stock` or `preorder` (preorder only for integrations eligible for preorders).
- **`condition`:** `new`, `refurbished`, `used`, `used_like_new`, `used_good`, `used_fair`, `cpo` and `open_box_new`.

What to do differently: when a page and the module disagree on any of these, use the developer reference values above, and still check the live specification before a large build, because the limits are volatile (as of December 2026).

One more conflict is not resolved. One developer page says `custom_number` fields accept whole numbers from 0 to 4,294,967,295; the field reference says whole numbers from -4,294,967,296 to 4,294,967,296. Both agree that fractions such as 5.5 are rejected `[M]`. The platform's pages disagree on whether negatives are allowed, so keep values at zero or above, which satisfies both.

Sources: F677, F672, F723–F725, F680, F681, F632, F713, F714.

#### Value formats in the field reference (new detail)
Each rule below is a validation rule: a value that breaks it can be rejected or can lower item quality `[M]`.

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

Sources: F670–F673, F675–F700, F701–F711, F726–F730, F650, F651, F652, F671, F612.

#### Capability switches and market-specific fields (new)
- **`disabled_capabilities`:** hides an item from selected channels. Four capabilities can currently be disabled: `mini_shops`, `marketplace_shops`, `ig_product_tagging` and `da`. Leaving the field out of an update may keep the old disabled state, so omission does not reliably switch a capability back on `[M]`. To re-enable, send the field explicitly.
- **`native_commerce`:** a blank or unrecognised value does not clear existing eligibility; set it to `No` to mark a product ineligible `[M]`.
- **WhatsApp:** `wa_compliance_category` is treated as `DEFAULT` when no category is set `[M]`.
- **Shops India data check:** when the check applies, `manufacturer_info` is required. If `origin_country` is not `IN`, both `importer_name` and `importer_address` must be filled; `importer_address` needs `street1` (a string) and `country` (a two-letter ISO code). A failed check can still limit the item's visibility in Shops for people in India `[M]`.

Mistake to avoid: assuming a blank cell reverses an earlier setting. For `disabled_capabilities` and `native_commerce` it does not.

Sources: F731, F715, F716, F722, F717–F721.

#### Update methods, Batch API and feed cadence (new detail)
**Why limits exist.** Updates reach Meta through three routes: scheduled feed fetches, one-time uploads and the Batch API (many item changes in one request). Each route has its own throughput, so choosing the wrong one makes prices or stock lag `[I]`.

| Rule | Value |
|---|---|
| Items per Batch API request | At most 5,000 |
| Batch API calls | Up to 100 calls per hour, up to 5,000 items |
| Processing time | Usually about 2 minutes; requests are asynchronous, so read the status and result to confirm each update worked |
| When to use Batch rather than single Graph API calls | When updating more than about 12 products at a time |
| Deleting through Batch | Always with a DELETE call to the API |
| Feed line size | At most 5 MB (5,242,880 characters) per line |
| Update feeds faster than every hour | Need the One-Time Direct upload method |
| Catalogs under 1 million items | Hourly updates need N primary replace feeds per hour; daily updates need N per day |
| Update Schedule | Changes only the items named in the feed; a Replace schedule rewrites the catalog |
| One-time upload from your computer | You choose Update or Replace, and can use both together |

Existing integrations built on Marketing API v26 keep working while v26 is supported `[M]`. (The module already records that v27 removes `/{catalog_id}/batch`.)

Rules that protect performance history `[M]`:
- Set out-of-stock items to `out of stock` instead of deleting them straight away, to keep ad learnings; delete discontinued products only after months.
- Avoid value flapping: do not let two update methods write different values to the same field, or buyers see different prices on repeat visits.
- A product set cannot be deleted by default while it is used in an active ad or shop collection. Adding `allow_live_product_set_deletion=true` to the delete request overrides that block. Use the override only after checking which ads would lose their products.
- Product-set cover images (collections): at least 600 x 600 pixels (no crop editing at that size), 800 x 800 or larger defaults to square, 1080 x 1080 recommended, JPG or PNG, up to 8 MB; the description has no minimum and a 200-character maximum. `integrity_review_status` can be `APPROVED`, `REJECTED` or `PENDING`.

Sources: F649, F611, F734, F735, F746, F747, F767–F773, F739, F989, F990, F648, F732, F772, F774, F775, F661–F667.

#### Quantity to sell, overselling and stock buffers (new detail)
This adds to the module's treatment of stock. Each customer order automatically lowers the quantity of the products it contains. After an order is acknowledged, you have a 30-minute buffer to update the quantity before the order is removed from the counter. At quantity 0 the product is marked out of stock and no more units can be bought `[M]`. The most effective way to avoid overselling is to pre-allocate stock to each sales channel. Fast-selling products usually need a higher out-of-stock threshold than slow ones. If you cannot fulfil an oversold order, cancel it with `reason_code` set to `OUT_OF_STOCK` `[M]`.

Worked example `[I]`: 10 units are in stock; a fast seller sells 4 units on Shops between two feed updates. If your own site also sells 8 units from the same pool, 2 units are oversold. Pre-allocating 5 units to Shops and 5 to the website makes the oversell impossible; a threshold of 3 on Shops would stop Shops sales at 3 units to leave a margin for sync delay.

Sources: F740–F745, F748, F733, F744.

#### Generic feed files API: shipping, menus, reviews (new)
The Generic Feed Files API uploads non-product files for a shop `[M]`.
- `update_type` is required; set it to `create` for a new file upload.
- **Shipping profiles:** the profile name is required and usually not shown to buyers. `applies_to_rest_of_world` is required, as the strings `'true'` or `'false'`. Each shipping-zone country is a 2-letter ISO 3166-1 alpha-2 code; the `states` parameter currently works only for the United States. `has_free_shipping` is written in quotes as `'true'` or `'false'`; `cart_minimum_for_free_shipping` is an amount, a space and a three-letter ISO currency code (for example 30.99 USD), and when it is provided `has_free_shipping` must be `true`. `applicable_products` is ignored when `applies_to_all_products` is `'true'`.
- **Navigation menus:** JSON with a root and items inside; `resourceType` must be `collection`, `product` or `other`.
- **Reviews:** ingested only if the shop status has been visible within the past two days.
- `error_priority` optionally limits upload error results to `high`, `medium` or `low`.

Sources: F593–F605.

#### Localised catalogs, Instagram and related notes (new)
- To find the catalog Instagram Shopping uses, open Settings, then Shopping in the Instagram app. Before creating Instagram Shopping posts, read the policy and accept the Terms of Service with your Instagram contact `[M]`.
- If main-feed items use several currencies, a tagged post can show mixed currencies to viewers worldwide. Localised catalogs usually localise currency, price and translated name or description `[M]`.
- The overrides API `keys` filter picks specific countries or languages, such as AE, US or DE `[M]`.
- You do not need several catalogs to advertise globally. When merging catalogs, do not change content IDs: that can reset event history for those products and hurt ad performance `[M]`.
- In Commerce Manager, the International coverage view shows localised data for every country and language at once, so you can spot missing localised fields. This matters because a shop can show only one currency: products priced in another currency are not shown in the shop `[M]`.
- Other catalog nodes: app and software items cannot be updated on the generic catalog node (use the Apps and Software node), and the apps-and-software edge cannot create product sets (use the Product Set node) `[M]`. The `limit` parameter on product-set edges sets the page size and is optional.
- Product deep links: for iOS, give iPhone or iPad app details only where they differ from the general iOS app `[M]`.
- A seller with no Business Manager can create one through Meta Help Center instructions. In developer mode, an app by default reaches only catalogs owned by the app's admins and developers `[M]`.
- A feed created with a schedule uploads on that schedule; a feed for direct uploads is created without one `[M]`.

Sources: F615, F737, F613, F614, F736, F616, F999–F1001, F982–F986, F617–F619, F635, F738, F587, F588.

#### Articles and publications catalog fields (new)
For publisher catalogs the developer page gives these limits `[M]`: name (title) up to 200 characters; description plain text, not all capitals, up to 9,999 characters; `image_url` a JPG or PNG of at least 500 x 500 pixels; `url` starting `http://` or `https://`; price as a number plus ISO 4217 code with a period decimal; `brand` up to 100 characters; `date_published` as YYYY-MM-DD; `in_language` an ISO language code such as `en`; `author` up to 30 items of 200 characters; `content_rating` required for restricted audiences under the advertising policies; `user_rating` 0.0 to 5.0 with one decimal; `custom_number` whole numbers only; `video_urls` direct download links, up to 20. In a partial update only the fields in the request body change.

Sources: F620–F634.

#### Ads CLI and datasets (new)
Catalog and dataset commands in the Ads command-line tool need a business ID, looked up in a fixed order (flag, environment variable, ad account); if none is found the command asks for one. A business admin must first accept the Meta business tools terms of service before a dataset can be created. The creator automatically receives ADVERTISE, ANALYZE and EDIT permission on the new dataset, and the dataset must be connected to the ad account before conversion ad sets and ads can use it `[M]`. In the Ads MCP tools, deleting a video template also deletes every video it generated, and neither deleting nor cancelling can be undone; the event-source health tool reports match rate, setup issues and 28-day historical match rate statistics `[M]`.

Sources: F580–F586.

#### Categories: more mapping examples and one rule (new)
Give each item the most specific category possible; a category can be a taxonomy path or an ID number, and names are not case sensitive `[M]`. More mappings from Google category to Facebook category: 173 Hats to Clothing & Accessories > Clothing Accessories > Men's Accessories > Hats; 187 Shoes to Clothing & Accessories > Shoes & Footwear; 152 Digital Cameras to Electronics > Cameras > Digital Cameras; 2764 Baby Transport to Baby Products > Baby Transport; 1604 Clothing to Clothing & Accessories > Clothing `[M]`.

Sources: F653–F660.

### 2.3 Catalog quality, diagnostics and review (continued)
**Module section:** [07 — Catalog and commerce, section 2.3](07-catalog-commerce.md) · **What changed:** new Commerce Manager screens and statuses

#### Reading the products list in Commerce Manager (new)
The products list shows the total number of products at the bottom left and a Variants column with the number of variants per product (such as extra sizes and colours). Use Columns to choose displayed information, the search bar to find products by keyword or ID, AI product search to describe what you want instead of typing keywords, and Add filter to narrow the list. For a product with variants, expand its row first, then click the variant. A product's status is shown at the top of its details page, and its Actions tab checks for issues that may stop it appearing in ads or the shop `[M]`.

#### Statuses that are easy to misread
- **Hidden in Shops** means you hid the product in your shop only; it can still appear in ads if otherwise eligible.
- **Not eligible for Shops** does not stop the product being used in ads `[M]`.
- An **Items invalid** warning or error can appear in the Delivery column of Ads Manager.
- Price issues listed are an invalid range, a price too high or too low, and a zero price; a mismatch between an item's currency and the storefront's dominant currency is also an issue; missing information for selling in India is an issue too `[M]`.
- Out-of-stock products do not appear in ads; they may remain in the shop marked out of stock `[M]` (the module gives the 56-day figure).

What to do: check Hidden in Shops before concluding that an item is missing from ads, because the two surfaces have separate rules `[I]`.

Sources: F965–F975, F977–F981, F987, F988, F1002, F1003.

### 2.7 Catalog creative tools (continued: image templates, creative flags, Instant Experiences, media rules)
**Module section:** [07 — Catalog and commerce, section 2.7](07-catalog-commerce.md) · **What changed:** new API detail

#### Image templates through the API (new)
`image_template_id` must be a numeric string resolving to an existing saved template. Ads Manager lets you apply an existing template to an ad but not create or edit templates `[M]`. Creative content cannot be edited: to change it, create a replacement creative and attach it to the ad by posting its `creative_id` to the ad. Changing only status or budget needs no template field. Read `image_template_id` back after saving to confirm the template attached. Failures: code 100 for a failed write, "not a valid template id" for a malformed or non-numeric ID, a does-not-exist error for an unknown ID `[M]`.

Sources: F862–F870.

#### Advantage+ creative settings for catalogs (new detail)
| API field | Ads Manager label | Effect |
|---|---|---|
| `adapt_to_placement` | Image touch-ups | Opt-in by default; fits images to the placements predicted to work best; 4:5 and 9:16 enabled by default. With no native image the image may be cropped, padded or both |
| `dynamic_partner_content` | Dynamic partnership ads | Shows active partnership ads from other campaigns in a collection with catalog items, without affecting those campaigns |
| `add_text_overlay` | Add Dynamic Overlays | Adds catalog item information as overlays |
| `hide_price` | Hide price | Hides price when likely to improve performance |

`enroll_status` accepts only `OPT_IN` or `OPT_OUT`. Under `asset_feed_spec`, `optimization_type` is required and must be `FORMAT_AUTOMATION`; `multi_share_end_card` is `true` when the carousel end card is used. Descriptions: up to three options, one free-form at most (it counts toward the three), each with one template tag at most, and a tag cannot be reused in another option; the first option is also listed under `description` `[M]`.

Sources: F871–F890.

#### Instant Experiences by API (new)
Creating one needs the Page ID; reading needs its CANVAS-ID; updating requires it to be unpublished, plus CANVAS-ID and element IDs; publish by POST with `is_published` true; delete an element with DELETE and its ID `[M]`. Templates have a fixed layout with replaceable content; the Get New Customers template has API ID 133471657203838 and the AR Experience template exists only in Ads Manager. A Button needs `button_style`; a Photo should use an already-uploaded Page photo. An empty dialog response means the viewer closed it early. An engagement audience uses the CANVAS-ID as `object_id`. On Instagram several elements are only partly supported: swipe-to-open footers show as Tap to open; carousel photos cannot link to other experiences and render as fit to width; buttons cannot link to another experience or the App Store; text has no right-to-left support, video no 360, and store locators are unsupported `[M]`.

Sources: F944–F964.

#### Instagram and Threads media rules, and previews (new)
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

Sources: F818–F858, F846, F859–F861, F976.

#### Dated item
On 7 May 2024 Meta said text generation now creates headline variations as well as primary text, and was testing text that reflects a brand's voice (a test, not a general release) `[M]`.

Sources: F1013, F1014.

### 2.8 Shops and the move to website checkout (continued: partner platform rules)
**Module section:** [07 — Catalog and commerce, section 2.8](07-catalog-commerce.md) · **What changed:** new platform and onboarding rules

#### Commerce platform best practices (new)
For platforms that connect sellers: a seller moving from another platform must first disconnect there, then redo the click-through flow. The commerce account ID is `merchant_settings_id` from the installation details. No channel ID in `facebook_channel` or `instagram_channel` means that channel is not enabled; Instagram Shopping status must be `APPROVED`. The catalog ID can be fetched from the Page ID or CMS ID; the Commerce Merchant Settings API needs the CMS ID, got by a GET to `fbe_business/fbe_installs` with the external business ID. A commerce account is backed by one Facebook Page owned by the same business and can connect several Instagram accounts `[M]`.

Cadence: a scheduled feed syncs every 15 minutes; read orders every 5 minutes and acknowledge them; Facebook cancels an order automatically if the seller misses the service-level agreement shipping time, and a cancelled order cannot be shipped. Upgrading offsite to onsite: begin listening when the Shop is set up. Downgrading: keep pulling orders 1 hour and handle fulfil, cancel or refund for 30 days. Deleting a Shop: stop listening 60 minutes later `[M]`. The privacy-policy locale uses BCP 47 (for example `en`); `korea_ftc_listing` is optional `[M]`. Partners must let sellers enter Pixel information, pass diagnostics to the seller, and add the Conversions API alongside the Pixel `[M]`.

Sources: F589–F592, F636–F647, F668, F669, F749, F750, F765, F766, F776.

#### Test accounts, eligibility and review status (new)
Test commerce accounts: US sellers only, cannot become regular accounts, limited number per Business Manager, no Instagram channel yet, test shop visible only to Page admins `[M]`. Page eligibility returns `reasons` only if ineligible, such as `PAGE_ALREADY_ASSOCIATED_WITH_ONBOARDED_CMS`, `VIEWER_IS_NOT_PAGE_ADMIN`, `VIEWER_IS_NOT_BUSINESS_ADMIN` and `PAGE_ADDRESS_NOT_SUPPORTED_FOR_SHOPS`. Troubleshooting checks: `cta` shows onsite or offsite; `shop_setup` must be in SETUP; missing payment is shown by `payment_setup`; a Shop is hidden unless `review_status` is `APPROVED`; `IN_REVIEW` hides it for up to 28 days. Rejected sellers must delete the CMS and set up again with different credentials such as a bank account. The only documented `review_status_reason` value is `UNKNOWN`; Instagram Shopping approval is not returned by the API `[M]`.

Marketplace: the seller must be on an allow list set by a Facebook representative, then click Activate Marketplace; Facebook Ops reviews. Programmatically set `marketplace_approval_requested` true; the request passes through several statuses, after which Meta checks seller policy compliance `[M]`.

Sources: F751–F755, F796–F813, F777–F782, F645.

### 2.9 Collaborative ads (continued: retail partner reporting)
**Module section:** [07 — Catalog and commerce, section 2.9](07-catalog-commerce.md) · **What changed:** new troubleshooting rules

Offline conversion reporting depends on the retail partner's setup. To investigate, give the partner the campaign ID, date range and expected versus actual conversions, and ask them to confirm events fire. The partner must send specific parameters: AddToCart needs `content_ids`, `content_type`, `contents` with quantity, `value` and `currency`; Purchase and AddToCart need quantity in `contents`. The advertiser cannot fix this; the partner must change its tracking. Low match rates can come from integrations sending group IDs instead of variant IDs `[M]`.

Sources: F991–F998.

### 2.10 Promotions and offers (continued: offers integration)
**Module section:** [07 — Catalog and commerce, section 2.10](07-catalog-commerce.md) · **What changed:** new integration rules

An [**offers integration**](14-glossary.md#offers-integration) is the work a platform does so offer discounts flow correctly through orders. Integrators must process fulfilment, cancellation and refunds for every Meta-supported offer type `[M]`. `amount_available_for_refund` on a line item shows what is still refundable, allowing for order-level discounts. Formula: price per unit x quantity fulfilled, minus fulfilled order-level promotions, minus total already refunded for that line. A Meta-funded offer does not reduce tax. For refunds on Meta-funded items, the refund splits between buyer and Meta in the same proportion paid at fulfilment `[M]`.

Worked example `[I]`: unit price 40.00 USD, 3 fulfilled, order-level promotion share 12.00 USD, 20.00 USD already refunded: 40 x 3 = 120; 120 - 12 = 108; 108 - 20 = 88.00 USD refundable. If Meta funded 25% of the discount, Meta's share of a refund follows the same proportion as at fulfilment.

Manual sync: POST to the uploads edge of the offer feed. Setting `public_coupon_code` opts a code into visible merchandising on Meta. Order-level allocations are recorded on cancellation objects for cancellations and on payment objects for fulfilments `[M]`.

Sources: F756–F764.

### 2.11 Travel, automotive and real estate catalog ads (continued: automotive ads API)
**Module section:** [07 — Catalog and commerce, section 2.11](07-catalog-commerce.md) · **What changed:** new automotive API detail

The vehicle catalog is named in `promoted_object` at campaign level; the ad set holds bidding and targeting. If `destination_type` is not set, the destination is the catalog's website URL `[M]`. Meta creates one vehicle set with all vehicles automatically. Product-set filters support ten operators (`i_contains`, `i_not_contains`, `contains`, `not_contains`, `eq`, `neq`, `lt`, `lte`, `gt`, `gte`); `lt`, `lte`, `gt`, `gte` work only on numeric fields `[M]`. The audience ID from a custom audience call goes in `dynamic_audience_ids` at ad-set level.

**Template tags** in double curly brackets are replaced with vehicle values when the ad is displayed, in text and URL; values are visible to people who click. Tags map to vehicle fields: BODY_STYLE, CITY, CUSTOM_LABEL_0 to 2, DEALER_ID, DEALER_NAME, DESCRIPTION, DRIVETRAIN, EXTERIOR_COLOR, MAKE, MILEAGE, MODEL, PRICE, REGION, SALE_PRICE, STOCK_NUMBER, TITLE, TRIM, URL, VEHICLE_ID, VIN and YEAR. All required vehicle details must be sent through vehicle events first. `template_url_spec` sets the click-through URL; if missing, the catalog URL is used. Static cards can mix with dynamic cards. Creating the ad needs ad set ID and creative ID `[M]`.

**Pixel events for automotive offers.** Fire ViewContent for vehicle or offer pages, AddToWishlist when a visitor saves or likes an offer, Lead for hard leads. `content_type` is required and must be `vehicle_offer`; `content_ids` is required for ViewContent, AddToWishlist and Lead, recommended for Search. Allowed values: `year` is the launch year (yyyy); `body_style` CONVERTIBLE, COUPE, HATCHBACK, MINIVAN, TRUCK, SUV, SEDAN, VAN, WAGON, CROSSOVER or OTHER; `transmission` AUTOMATIC, MANUAL, OTHER or NONE; `fuel_type` DIESEL, ELECTRIC, FLEX, GASOLINE, HYBRID, PETROL, PLUGIN_HYBRID, OTHER or NONE; `drivetrain` 4X2, 4X4, AWD, FWD, RWD, OTHER or NONE; `price` as cost, a space, ISO code; `preferred_price_range` a min and max array with up to 2 decimals. Place the pixel on every relevant page, not only the optimised ones `[M]`.

Sources: F891–F925, F926–F942, F938–F940.

### 2.12 Ratings, reviews and content feeds (continued: review feed fields)
**Module section:** [07 — Catalog and commerce, section 2.12](07-catalog-commerce.md) · **What changed:** more schema rules

A [**review feed**](14-glossary.md#review-feed) is a file of customer reviews that a store sends to Meta. Rules `[M]`: rating is a required integer 1 to 5; `createdAt` (CSV `created_at`) is required in ISO 8601; each `secondaryRatings` value is an integer 1 to 5 (5 best); merchant reply content is a required non-empty string with UTF-8 emojis; product `url` (and each variant's `url`) is a required link to a detail page on the store's own site. If `reviewer.reviewerID` or `reviewer.isAnonymous` is given, `reviewer.name` becomes required. `country` must be ISO 3166 alpha-2; `merchant_response.language` ISO 639-1. `storeUrls` lists only domains the store owns, never third-party seller sites such as amazon.com. Products sharing reviews are linked by a `groupID` or by listing variants in `variants`. Reviews are ingested only if the shop was visible in the past two days.

Sources: F783–F795, F602.

### 2.13 Value optimisation for profit in catalogs (continued: margin field rules)
**Module section:** [07 — Catalog and commerce, section 2.13](07-catalog-commerce.md) · **What changed:** new field rules

[**Value optimisation for profit**](14-glossary.md#value-optimisation-for-profit) asks Meta to optimise toward profit, using a margin you attach to each product. Use a period as the decimal point in `estimated_margin`; it can be negative for loss-making products. Purchase events must include `content_ids` or `contents` matching catalog IDs. Meta multiplies each product's margin by the quantity in `contents` `[M]`.

Worked example `[I]`: a purchase of 3 units of a product with `estimated_margin` 6.50 USD gives 3 x 6.50 = 19.50 USD margin for that line; a loss-maker at -2.00 USD, 2 units, contributes -4.00 USD.

Sources: F814–F817.

## Practitioner evidence on these changes

#### Andromeda-era test results and catalog performance (2.6)
All of this is from one agency's own accounts or from commentary; it is not controlled evidence about catalog ads. "Andromeda" is a name these sources use for a Meta change they say rolled out in late 2025; none of the sources read defines it, and the platform pages in this part do not mention it.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vaizle, vendor (report dated 31 Dec 2025) `[P]` | Report covers 30 of the author's own tests across 9 active ad accounts between 15 October and 11 December 2025 | Accounts run by the author's agency; mainly ecommerce and D2C, some lead generation | Adds a scale and window; no per-test figures are given, so it cannot be checked against Meta's pages |
| Vaizle, vendor `[P]` | Video-first setups beat static-heavy and carousel-heavy setups after Andromeda | Verdict given without per-test numbers; same window | Not a Meta statement. Meta's page says catalog ads accept video creatives and that catalog videos can be shown with images; it gives no ranking of formats. On Threads, catalog ads cannot use video at all (see above) |
| Vaizle, vendor `[P]` | After Andromeda rolled out, some campaigns underspent or spent in bursts despite healthy budgets | Observed in the author's accounts, ecommerce and lead gen, late 2025 | No Meta page read describes this; do not read it as a rule |
| Vaizle, Account E `[P]` | Advantage+ catalog ROAS 5.72 on INR 57,354.99 spend with 116 purchases. Implied revenue about INR 328,078 and spend per purchase about INR 494 `[I]` | D2C footwear ecommerce with catalog-friendly best-selling items; 15 Oct to 11 Dec 2025; INR | New; a single account, no control group, so it does not show catalog ads caused the result |
| Vaizle, Account G `[P]` | Advantage+ with the all-products catalog spent INR 1,428.79 and produced no purchases | D2C fashion and lifestyle ecommerce; same window | New; very small spend, so no conclusion about the product set. It does fit the official advice to build product sets of relevant products only |
| Haus chief strategy officer, via AdExchanger (29 Oct 2025) `[P]` | Haus's Advantage+ findings do not account for recent Andromeda personalisation updates | Caveat in an opinion article; region not stated | Qualifies the Haus figures in module section 3.5: they may predate the Andromeda changes |
| Admiral Media, agency `[P]` | Start Advantage+ app campaigns with a cost or install goal; move to value-based bidding and target ROAS only once conversion data is stable | Opinion on app campaigns; no numbers | About app campaigns, not catalog ads; it is consistent with Meta's general advice on stable data but is not a catalog rule |

Sources: F39, F40, F41, F42, F43, F327, F370.

#### 2.7 Catalog creative
One agency states a testing habit; no numbers are given.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), practice for Advantage+ app campaigns | Do not change the bid strategy and the creative pool in the same week, so the effect of each change can be read | Opinion; no numbers; stated for app campaigns, not catalog ads | No official page covers it; it is a testing habit, not a Meta rule `[P]` |

Sources: F423.

#### 2.13 Value optimisation for profit
One practitioner gives a quality threshold that Meta does not publish.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib (practitioner article) | Event Match Quality (EMQ, Meta's 0–10 score of how well event data matches people) above 7.0 before launch; the same article also cites 6.0 | Practitioner advice; no method; EMQ is a different measure from the catalog match rate | Meta sets no pre-launch EMQ threshold; it says higher match quality gives better results. Meta's only stated threshold here is catalog match rate above 90 percent |

Sources: F574.

#### Practitioner tests after the Andromeda changes (account data)
Two practitioner reports test structure choices in 2025 accounts; neither is catalog-specific and none changes a platform rule.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vaizle, practitioner insights, 31 December 2025 | 4 to 6 ads per ad set worked better than 1 to 2 | Own accounts; broad, Advantage+ and catalog exploration; Oct-Dec 2025 | Disagrees: Meta's help page on ad volume warns that too many ads each deliver less and prefers one dynamic-creative ad |
| Vaizle, Account D | Open targeting plus video: ROAS 3.659 on INR 12,052.61 with 61 purchases (one line); across the setup 125 purchases, ROAS 2.48 | Own test; D2C snacks; 15 Oct to 11 Dec 2025 | Not covered by platform pages |
| Vaizle, Accounts A and G | Open targeting ROAS 2.28 (INR 18,174.38, 23 purchases); Advantage+ best sellers ROAS 2.36 (INR 8,537.32, 17 purchases); tROAS 4.5 gave 3.98 on INR 3,670.12 (6 purchases) but spend fell below budget | Small samples; apparel and fashion | Not covered by platform pages in this update |
| Vaizle, Account F tCPA | Rows of 25 purchases at CAC INR 641.62 and 41 at INR 886.33; not every tCPA ad set worked | Education funnel | Not covered by platform pages in this update |
| Vaizle, Account B | Excluding two regions: ROAS 3.04 (INR 14,051.54, 25 purchases) vs one region only: 1.69 (INR 21,577.73, 27 purchases) | Fragrance; regions anonymised | Not covered |
| Vaizle, summary of 9 accounts | Gender splits and over-segmentation consistently underperformed; Account I lead gen: cheaper CPL but not advised if backend quality disagrees | No figures for the verdict | Not covered by platform pages in this update |
| Haus (incrementality vendor), AdExchanger, 29 October 2025 | Meta drives almost 20% average lift on the primary KPI; advises testing automation against incrementality | 640 tests, 18 months, geo-lift | Adds the 20% figure to the module's Haus rows |
| Admiral Media (agency), undated | About 50 optimisation events in 7 days to exit learning; client cases (e.g. ChatPDF ROAS +320%, CAC -42% after consolidating with value bidding) | App campaigns, agency case studies | The 50 events agrees with platform guidance; cases are not catalog evidence |
Sources: F1018–F1044.

## Field hypotheses (untested)

#### Catalog feeds and product sets (2.2, 2.3)
Claims from creator videos (summarised by an AI notebook tool, so each carries summary error) `[S]`:

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video, "How To Create A Custom DPA Catalog From Scratch for Facebook Ads in 2026" `[S]` | Standard 4×5 product images show white bars unless custom catalog frames or feeds are applied | Run the same product with a 4:5 image and a 1:1 image and compare previews on each placement | Partly agrees: the module gives the cropping and fill options; no page found describes white bars as the default |
| Same video `[S]` | Images from a custom catalog CSV feed are cropped to 1:1 in standard Meta ad previews | Preview a non-square image in each placement | Disagrees as a general rule: Meta says Instagram Stories catalog ads are cropped to 1:1, and Facebook image ads with flexible ratio off are cropped to 1.91:1. The claim is true only for Stories |
| Same video `[S]` | Customer-photo (UGC) catalog feeds updated continuously help scale dynamic product ads through creative diversity | Add UGC images to a test product set and compare with a control set | New; Meta says nothing about it |
| Same video `[S]` | Custom video product feeds can be made by putting video URLs in a catalog spreadsheet | Upload a feed with `video[0].url` and check the product's videos | Agrees with the module's `video[0].url` field |
| Same video `[S]` | Keyword-rich product titles act like search optimisation and tell the algorithm whom to target | Rewrite titles for half the products and compare results | New; no Meta page says titles steer targeting |
| Video, "How to Create Advantage+ Catalog Ads in Meta (Step-by-Step Guide)" `[S]` | Catalogs are created through Shopify, WooCommerce or manually in Commerce Manager | Confirm in Commerce Manager | Agrees with the module's list of sources (which is longer) |
| Same video `[S]` | Running catalog ads needs a catalog, a connected website or Shopify store, and a Meta tracking pixel | Create a catalog without a Pixel and try to publish | Partly agrees: the module says a Pixel or SDK is required for Advantage+ catalog ads and match rate, but not to create a catalog |
| Videos on product sets `[S]` | Product sets group items by category, brand, availability, size, colour, price or custom label, can keep products together in one carousel, and filtering by country avoids showing the wrong currency symbol to international audiences | Build a set for each audience and compare | Partly agrees with the module's product-set section (see 2.5); the currency point matches the official note that one feed holds one currency |
| Video, "How to Create Product Sets in Meta Advantage+ Catalog Ads" `[S]` | Meta AI predicts buyer interest and shows those products first in carousels | Compare carousel order across viewers | Agrees with the official statement that Meta chooses products per person; the ordering detail is not published |
| Video, "How to Setup Facebook Catalog Ads (2025)" `[S]` | A linked Meta pixel is required so the platform learns which users view and buy products | Create and fill a catalog with no Pixel | Contradicted for catalog creation: a catalog can be filled by feed, partner platform, website, social media, Batch API or Pixel, and the Pixel is not required to create one. For product retargeting, Meta needs Pixel or App Events signals |

Sources: F290–F297, F328–F331.

#### Catalog image fields: AI-assistant answers `[A]`
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI, quoting catalog data specification articles `[A]` | Each product can have up to 20 image fields, `image[0].url` to `image[19].url` | Upload a product with 21 images and check which are kept | The module records that Meta pages give 10, 20 and 50 as the extra-image limit and states no single figure; this answer does not settle it |
| Meta AI, same source `[A]` | Product images must be JPEG or PNG, at least 500 × 500 pixels and under 8 MB | Upload a 520 × 520 image | Agrees with the module's `image_link` row; the 600-pixel rule for catalog ads (above) is stricter |

Sources: F288, F289.

#### 2.7 Catalog creative (video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creative testing video (with Jon Loomer), 2026 `[S]` | Linking video ads to a product catalog lets Meta tools create creative variations across placements automatically | Link a catalog to a video ad in a test ad set and compare the previews per placement | Partly supported: the module says Meta shows product video or image by likelihood of response |
| Advantage+ catalog ads walkthrough video `[S]` | Three main formats: single image, carousel, collection with an Instant Experience | Check the format list in Ad setup | Agrees with the module's formats; quotes the platform |
| Same video `[S]` | Editing catalog image templates lets you add a PNG logo or discount badges, control cropping and pick background colours | Open a template in Commerce Manager and look for the controls | Agrees with the module's template layers; quotes the platform |

Sources: F424–F426.

#### 2.7 and 2.8 AI-assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant `[A]` | Ads showing product media (Advantage+ catalog ads) require ViewContent, AddToCart and Purchase Pixel events; the assistant cites a Help Centre article | Read the catalog's event diagnostics | The module's diagnostics section names a check for these three events; the article itself was not seen |
| Meta AI assistant `[A]` | Shops ads are learning limited unless they reach 17 website purchases and 5 Meta purchases within 7 days | Read the delivery status of a Shops ad set after 7 days | A Meta Help Centre page states that a Shops ad set is learning limited if it has not produced at least 17 purchases through the website and 5 through Meta after 7 days [M] ([source](https://www.facebook.com/business/help/269269737396981)); the module also gives the general figure of about 50 results in 7 days |
| Meta AI assistant `[A]` | Send `content_type` for best delivery, though the Help Centre does not mark it required | Compare delivery with and without it on a test catalog | Agrees with the module's note that the Help Centre and developer FAQ disagree |
| Meta AI assistant `[A]` | The 20-image limit applies across catalog verticals (products, apps, publications) | Upload 21 extra images to an item in each catalog type | Matches the 20 in the articles and publications reference; not reconciled with the 10 in the best-practice page |

Sources: F422, F477, F566, F567.

## What is still not known

- Whether the `vertical` field can be omitted when creating a catalog through the API: a developer page states that `vertical` is required when creating a catalog through the API [M] ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/get-started/supported-products-services.md)); the other page that gives `commerce` as the default is not reconciled with it.
- Whether the Commerce Manager catalog types and the API vertical values are the same list; the API list has values (such as adoptable pets and offer items) that Commerce Manager types do not show.
- The value that clears a stored `wa_compliance_category`, and the `disabled_capabilities` values for Marketplace and Instagram tagging; only `da` and `mini_shops` appear on the pages read.
- The names of tabs where item issues are listed: the developer page says Issues, a Help Centre page says Actions.
- Whether the first two hotel-migration milestones (9 July and 10 August 2026) happened; no page read confirms them, and no fact read is dated after 1 December 2026.
- How the two category-depth rules and the module's "ideally two to three levels" interact when a catalog has only one level in Meta's list.
- Andromeda is not defined by any platform page read; there are no per-test figures, no control groups and no catalog-specific results.
- When the Threads limits (no video, no static cards, no engagement actions) will change: the page says "currently" without a date.
- Pages that were placed in this part but belong to other sections (offers, review feeds, creative templates, collaborative ad segments) are not covered here; later parts cover them.
- The number of extra images per item: pages give 10 and 20 (and the module records 50); no page says which applies to which catalog type or placement.
- Whether the 30 MiB image and 500 MiB video upload limits apply to feed fields or only to the Ads connector upload tool.
- Whether the `PROMOTIONS` generic feed type and the `OFFER` Offers API feed type are the same thing under two names.
- Meta states that as of September 2025 Shops on Facebook and Instagram use website checkout, where buyers are sent to the seller's own website to complete the purchase [M] ([source](https://www.facebook.com/business/help/1314349509894768)); which of the onsite-checkout rules (quantity to sell for checkout surfaces, `native_commerce`, `cancel_order`, allow list, onsite regions, 30-minute buffer, refund rules) still apply, and whether Order Management endpoints were blocked at API v26.0, is not known.
- What the "agreed strategy" for `availability` and `quantity_to_sell_on_facebook` is, and how order-level discounts are spread across line items.
- What MBE stands for in the partner integration page.
- Whether the 9 July 2026 hotel catalog milestone took place as the guide states; no later page confirms it.
- Field specifications for travel (flights, destinations) and real estate catalogs; the automotive pages here do not list the required vehicle fields.
- Any Meta threshold for Event Match Quality before launching profit optimisation; Meta states none.
- Whether the "ad template" `additional_image_index` has a documented maximum value.
- Whether `custom_number` accepts negatives: two developer pages disagree (0 upward vs plus or minus 4,294,967,296).
- The internal size limit for a video after compression, which Meta does not state.
- How to clear a stored `wa_compliance_category`, and whether omitting `disabled_capabilities` ever re-enables a capability: no page says.
- The documented `review_status_reason` values beyond `UNKNOWN`, and how many test accounts one Business Manager may hold.
- Instagram Shopping approval status: not available through the commerce API [M] ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/platforms/onboarding/troubleshooting.md)).
- Whether the Vaizle results hold for catalog ads: the accounts were not catalog-only.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [07-catalog-commerce](07-catalog-commerce.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said Meta's own text gave September 2025 only for the end of checkout, and no Meta page stated the fee. A Meta developer page states that Shops checkout on Facebook and Instagram ends on 4 September 2025 and that buyers are sent to sellers' own websites [M] ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/concepts/architecture.md)). Still not known: the transaction fee.
- **Open question:** The module said no Meta page was found saying a high match rate enables shops and the machine learning of dynamic ads. A Meta page states that a high match rate means most product events on the website or app can be matched to catalogue products, so ads can show the most relevant products [M] ([source](https://www.facebook.com/business/help/1183006658734497)). Still not known: whether it enables shops or the machine learning.
- **Open question:** The module said it was unclear whether a Pixel or SDK connection is required, as one vendor called it optional but recommended. A Meta page states that to run ads showing product media, the catalogue must be in Commerce Manager, the Meta pixel must be installed on the website with required events, the Meta SDK must be installed if there is a mobile app, and the pixel or SDK must be connected to the catalogue [M] ([source](https://help.instagram.com/321000045119159)).
- **Open question:** The module said the recommended feed cadence was not known (daily replace plus frequent updates, or hourly update plus weekly or monthly replace). A platform page states Meta recommends a daily Replace plus more frequent Update schedules [M] ([source](https://www.facebook.com/business/help/397103717129942)), and other Meta advice also allows an hourly Update with a weekly or monthly Replace, with at least 10 minutes between Replace and Update on one feed [M] ([source](https://www.facebook.com/business/help/2284463181837648)).
- **Open question:** The module said the number of additional images, the units of the `rich_text_description` limit, and the allowed `availability` and `condition` values were not known. A platform page states up to 50 extra images, availability values in stock, out of stock and preorder (eligible integrations only), and condition values new, refurbished, used, used_like_new, used_good, used_fair, cpo and open_box_new [M] ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/reference.md)). Still not known: the units of the `rich_text_description` limit.
- **Open question:** The module said it was not known whether the product video replaces the hero image when likely to improve cost per result, or is shown by which the person is more likely to respond to. A platform page states that product-media ads show whichever image or video a person is more likely to respond to [M] ([source](https://www.facebook.com/business/help/1425663274646029)), and another states that in Advantage+ catalog ads the Allow product video setting is on by default and videos replace images when likely to improve cost per result [M] ([source](https://help.instagram.com/321000045119159)).
- **Open question:** The module said it was not known whether Shops ads support more than the Purchase event and whether a Website and shop destination remains in Ads Manager. A platform page states the Website and shop location is listed under the Sales objective and supports only the Purchase conversion event and the Click-through attribution setting [M] ([source](https://www.facebook.com/business/help/416997652473726)). Still not known: whether the page reflects the current Ads Manager screen.
- **Open question:** The module said it was not known whether Extended Audience Retargeting and Retailer custom audiences are separate products. A platform page states they are separate Partner Premium Options (retailer add-ons), each with its own field in the update call [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/collaborative-ads/partner-premium-options.md)).
- **Open question:** The module said the exact day checkout ended was not known (end of August or 4 September 2025). A platform page states that Shops checkout on Facebook and Instagram was to end on 4 September 2025 [M] ([source](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/project-guide.md)).
- **Open question:** The module said the types of `price` (string with currency versus integer) and `tags` (array versus comma-separated string) conflict for media-title catalogs. A platform page states that on update `price` and `sale_price` are integers in the smallest currency unit, such as cents [M] ([source](https://developers.facebook.com/documentation/ads-commerce/catalog/reference/media-titles.md)). Still not known: the type of `tags`, and whether the string form of `price` applies to other calls.

## Check yourself

1. What is the minimum image size for Advantage+ catalog ads, and how does it differ from the feed's acceptance size?
   **Answer:** Product feed images must be at least 600 pixels in width and height for Advantage+ catalog ads. The feed itself accepts images of at least 500 x 500 pixels.
2. You send a stock figure of 10 and two orders arrive that you have not yet acknowledged. How does Meta count what is available?
   **Answer:** Available inventory is the inventory you provided minus orders not yet acknowledged. After you acknowledge an order, you get a 30-minute buffer before it is removed from the counter, so you can send an updated stock figure.
3. A product shows "Hidden in Shops". Can it still appear in ads?
   **Answer:** Yes. It means you hid the product in your shop only, and it can still appear in ads if otherwise eligible. Out-of-stock products, by contrast, do not appear in ads.
4. You upload an update file to remove a sale price. What should you do, and what should you avoid?
   **Answer:** Set `sale_price` to 0 or empty and upload the file. Do not delete the whole `sale_price` column, because an update upload ignores fields missing from the file and the old sale price would stay.
5. By what date must hotel catalogs managed through the API be migrated, and what happens afterwards?
   **Answer:** Migration must be complete by 10 February 2027. After that, only the new hotel catalog assets can be managed and legacy catalog management is blocked, though historical data on legacy catalogs stays readable.
6. A purchase contains 3 units of a product with an `estimated_margin` of 6.50 USD. How much margin does Meta count for that line?
   **Answer:** Meta multiplies the margin by the quantity in `contents`, so 3 x 6.50 = 19.50 USD.

## Connects to

- [07 — Catalog and commerce](07-catalog-commerce.md): the module this supplement updates
- [04 — Bidding and budget](04-bidding-budget.md): value optimisation for profit (section 2.13) links to its section 2.3
