# 07 — Catalog and commerce ads: product data, matching, product sets, Shops

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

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

## 2. Mechanics

### 2.1 What a catalog is, and why catalog ads exist

**What it is.** A catalog is the list of products (or other items) from which ads and Shops are built. Meta lists what catalog data feeds: ads showing product media, the "Show products" option next to other ad creative, product tags on Instagram, AI shopping in Meta's assistants, Shops and Shops ads, direct checkout, and collaborative ads `[M]`. Meta says the catalog can be used across all Advantage+ sales campaigns `[M]`.

**Why the system works this way.** A conversion-optimised campaign asks Meta to find people likely to take an action. In a shop with many products the action is only likely for a specific product. Splitting the problem in two lets each part do what it is good at `[I]`: the catalog carries stable facts about each product (name, price, image, link, stock), and the Pixel or app SDK carries the person's behaviour. Meta then ranks which catalog items suit which person, using events from the Pixel, the SDK or on-platform activity `[M]`. The ad is assembled at delivery, so price and stock changes in the catalog reach the ad without a new ad being written `[M]`.

**The three parts.** Meta's developer documentation describes three parts: a catalog feed (images, descriptions, prices); the Pixel or app events, which measure actions and build audiences; and ads generated from the catalog that show items matching the audience `[M]`. The first two must be joined, which is what the Pixel or SDK connection and the match rate in 2.4 are about. A Pixel or app SDK connected to the catalog is required for Advantage+ catalog ads and for match-rate reporting `[M]`.

**Catalog types.** Chosen at creation, not changeable: Products; Travel (hotels and rentals, flights, destinations); Automotive (vehicles for sale, vehicle financing offers); Streaming media; Apps and software; Publications; Professional services; Activities; Property; Local products and services; Other `[M]`. The catalog API calls the non-commerce kinds "verticals" (media titles, apps and software, articles and publications, services, activities) and each restricts which item types it accepts: a hotel item cannot be added to a commerce catalog `[M]`. Whether these two lists describe the same thing is not stated; the API vertical parameter and the Commerce Manager types are probably different scopes `[I]`.

**One catalog or several.** Meta recommends one catalog holding all products, for consistency and accuracy across ads `[M]`. Separate catalogs are for different catalog types (for example products versus travel). One Meta page says "one catalog per product or service type", which agrees with this reading `[M]`. The mechanism is in 2.4: several catalogs sharing one Pixel can each show a lower match rate `[M]`.

**Where you see it.** Commerce Manager (Get started, or Assets, then Catalogs). Creating a catalog needs a business portfolio in which you have full control `[M]`.

**Decision it drives.** Whether to use catalog ads at all depends on whether you have more than a few products and a working Pixel; which catalog type to create depends on what you sell. Choose the type deliberately because it cannot be changed `[M]`.

**Common mistakes.** Creating a second catalog for convenience (it splits events and review); creating the wrong type; assuming the catalog fills itself from the website (the Pixel source works only for product catalogs and needs microdata tags on product pages, see 2.2).

Sources: T07-A official#F1–F2, F6–F7, F184–F185, F188–F189, F159, F186; official-dev-ads#F1; official-dev-catalog#F9, F90–F91; T07-B official#S1, F7, F122.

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
| `rich_text_description` | Optional HTML subset (p, b, i, ul, li); shown in Shops, not supported in ads; a plain `description` is still required as fallback `[M]` |
| `availability` | Help Centre: `in stock` or `out of stock`. The developer reference also allows `preorder` for eligible integrations `[M]` |
| `condition` | Help Centre: `new`, `refurbished`, `used`. The developer reference lists more values (such as `open_box_new`, `cpo`) `[M]` |
| `price` | Number, space, three-letter ISO 4217 currency code, full stop as decimal separator, no symbol (for example `9.99 USD`). One currency per data file `[M]` |
| `sale_price` | Must be below `price` or it is not shown. `sale_price_effective_date` takes two ISO 8601 timestamps; without it the sale price stays until removed `[M]` |
| `link` | Starts with http:// or https://; must return HTTP 200; for Shops the domain must belong to the business and not be a Facebook domain `[M]` |
| `image_link` | JPEG or PNG, at least 500 × 500 px, under 8 MB. To replace an image you must change its URL, otherwise the change is not noticed `[M]` |
| `additional_image_link` | Extra images. Meta's pages give 10, 20 and 50 as the limit; no single figure can be stated `[M]` |
| `brand` | Up to 100 characters `[M]` |
| `item_group_id` | Shared by variants; up to 100 characters, case-sensitive, not equal to any `id` `[M]` |
| `gtin` / `mpn` | GTIN digits only, no dashes; give it only if certain. `mpn` up to 100 characters `[M]` |
| `google_product_category`, `fb_product_category` | Name or ID; most specific category, ideally two to three levels deep; if none is supplied Meta assigns one from other fields; a supplied Facebook category overrides it `[M]` |
| `size`, `color`, `material`, `pattern`, `gender`, `age_group` | Variant and attribute fields; `size` is required for Shops and for categories such as clothing and shoes `[M]` |
| `status` | `active` (default) or `archived`; only active items show in ads or Shops. The older name `visibility` still works `[M]` |
| `shipping` | `Country:Region:Service:Price`, for example `US:NY:Ground:9.99 USD`; powers the "free delivery" overlay when the price is `0.0` and the rule covers a whole country `[M]` |
| `quantity_to_sell_on_facebook` | Shops only; whole number; 999,999 for in stock with no tracked quantity; required for checkout-related use `[M]` |
| `internal_label` | Up to 5,000 labels per product, 110 characters each, visible only to you, used to build sets `[M]` |
| `custom_label_0` to `4` | Text up to 100 characters each; `custom_number_0` to `4` whole numbers `[M]` |
| `video[0].url` to `video[19].url` | Up to 20 direct-download video links, up to 200 MB each `[M]` |

Meta's pages disagree on several limits (the number of extra images, whether `rich_text_description` is limited in characters or bytes). Where the two differ, this module gives the Help Centre value, notes the developer reference's figure, and advises checking the live specification before building. Meta also states that items on Shops India need `manufacturer_info` where it applies, and that `product_disclosures` (up to 20 per product) are required for products that need them `[M]`.

**Variants.** Variants share an identical `item_group_id`; each has its own unique `id` and differs by at least one variant attribute; a different main image alone does not make a distinct variant. Every variant in a group fills the same variant fields (size, colour and so on), including out-of-stock ones. A manually created product can have up to 100 variants; a data feed up to 800 for one product, with a Commerce Manager warning above 300 `[M]`. Worked example: a T-shirt sold in 3 sizes and 4 colours is 12 rows, each with a unique `id` (for example `tee-S-red`) and the same `item_group_id` (`tee-shirt`) `[M]`. Keep the product's original `id` on one variant and all variants in the same feed, because the old `id` carries the event history; replacing a feed without variants by a variant feed deletes the old ID and can harm Advantage+ catalog ads because ranking must be rebuilt `[M]`.

#### 2.2.4 Scheduling, replace versus update

A feed can be uploaded once or fetched on a schedule. Commerce Manager schedules are hourly, daily or weekly; the API also accepts monthly `[M]`. A scheduled fetch cannot run more often than once an hour; for faster changes Meta points developers to the Batch API (one developer page names a Direct Upload API for the same purpose; read the `items_batch` reference before relying on either) `[M]`. A scheduled feed that fails several times may pause; resume it from Settings, Schedules `[M]`.

Why two upload types exist `[I]`: a catalog changes in two ways, rarely (products come and go) and constantly (price, stock). Re-reading the whole file for a price change is slow, and deleting products only by omission needs the whole file. So Meta offers both.

- **Replace** (the default for scheduled uploads): the file is the whole truth. New products are added, existing ones updated, and products not in the file are deleted. It is slower `[M]`.
- **Update**: faster; adds and updates only; products or fields missing from the file are ignored. To delete one product, add a `delete` field set to true and upload once; to clear a field, leave it empty (or 0 for `sale_price`) and upload once `[M]`.

Meta gives two cadence recommendations that differ. One page says most businesses should run a daily replace plus more frequent update schedules; another says to combine an hourly update schedule with a weekly or monthly replace schedule to remove outdated products. Replace and update schedules on the same feed must be at least 10 minutes apart; schedule the upload after your own feed refresh (feed updated at 09:00, upload at 09:15) `[M]`.

Worked example `[I]`: a shop's feed is rebuilt at 02:00. It sets an hourly update schedule (price and stock changes reach Meta within the hour) and a weekly replace schedule (a product dropped from the feed on Tuesday is deleted by Sunday). If the shop used only an update schedule, a product removed from the file would stay in the catalog indefinitely.

**Other rules.** A given product `id` can exist in only one product feed at a time. A supplementary feed can only update items that already exist, never add or remove them. Do not mix item-level API writes with feed-managed items, because Meta does not track API-created items in the feed `[M]`. When several data sources update the same field, Commerce Manager's data source priorities decide (the lowest number wins); a skipped field returns the warning `property_blocked_by_source_prioritization_processor` `[M]`. Product data rules (Data sources, Settings, Add rule) can change capitalisation, find and replace, set a default value or apply a regular expression to future uploads `[M]`.

**Out-of-stock items.** Meta recommends marking items out of stock rather than deleting them, so that people can still be retargeted with similar available items; out-of-stock products are not shown in ads and stay in Shops for up to 56 days marked "sold out"; archived items are not shown anywhere `[M]`. For discontinued products one developer page advises setting `visibility` to staging; this is probably stale since `status` replaced `visibility` `[I]`.

**Batch API.** `POST /{catalog_id}/items_batch` carries creates, updates and deletes for many items in one request (requires `item_type`); `localized_items_batch` handles localisation; status is read with `check_batch_request_status` using the returned handle. Payloads are limited to 30 MB and 5,000 items per request (30 MB set on 8 October 2025) `[M]`. The older `POST /{catalog_id}/batch` is deprecated and unavailable from Marketing API v27 (released 4 November 2026) `[M]`. Meta's developer page says batch is mostly used for stock, and that fast-selling items should keep volatile fields (stock) in the batch and the rest in a scheduled feed, with no field in both `[M]`. No rate limit for the Feed, Batch or Diagnostics APIs was found.

**Localisation.** A catalog can be localised with country and language override feeds: price, sale price, status and availability may be given only in a country feed, never in a language feed (a change dated 2 October 2024, announced for API v22.0). Viewer precedence: language-and-country values, then language values, then country values `[M]`. An item may carry localised fields for at most 350 language-and-country pairs, and a catalog over 100,000 items must use one feed per language or country `[M]`.

**Where you see it.** Commerce Manager, Catalog tab, Data sources (feeds, schedules, "Request update now", upload summary); Products tab (each product's "Added by" source).

**Decision it drives.** Which source owns which field (images from the partner platform, prices from the data feed), how often to run update uploads, and whether to rely on replace to remove products.

**Common mistakes.** Uploading an XML or CSV file that has the wrong number of columns (a feed-level error); using the same image URL after changing the picture; leaving example rows in a template; a replace upload with a partial file (it deletes everything not in the file); updating prices by hand in Commerce Manager when a partner sync owns the field (the next sync overwrites it).

Sources: T07-A official#F40–F72, F167–F168, F190–F195, F210–F211, F215–F228, F233–F238; official-dev-catalog#F1–F5, F10–F12, F24–F28, F31–F34, F36–F39, F42–F45, F47–F61, F66, F79, F89, F100, F111–F112; changelog#F10, F48, F76; T07-B official-dev-catalog#F23.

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

Sources: T07-A official#F84–F87, F152–F158, F162, F196; official-dev-catalog#F6–F7, F16, F29–F30, F46–F48, F53, F105; official-dev-ads#F49; social#F16, F18.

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

Sources: T07-A official#F6, F20–F32, F41, F80, F111–F117, F151, F161, F217; official-dev-catalog#F13–F16, F79; official-dev-ads#F66, F68; meta-ai#F9 (AI answer).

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

Sources: T07-B official#F19, F33–F39, F68, F93–F110, F239–F241; official-dev-ads#F3, F67–F75; official-dev-catalog#F94–F98.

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

Sources: T07-B official#F2–F7, F13–F18, F31, F122, F141–F151, F207, F209, F250, F271–F273; official-dev-ads#F1–F9, F25, F66; changelog#F26, F41, F49, F55, F70; meta-ai#F1–F4, F17, F19 (AI answer); T01 official#F22.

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

Sources: T07-B official#F12, F50–F51, F61, F66, F123–F144, F148; official-dev-ads#F10–F23, F30–F49, F82–F90; changelog#F9, F18–F19, F66, F80.

### 2.8 Shops and the move to website checkout

**What a Shop is.** A storefront on Facebook and Instagram; you tag catalog products in posts, and customers browse tagged content (including the Explore tab). A shop is required for Shops ads. Ads can carry product tags, or shopping posts can be boosted without a shop `[M]`. Shops keep their home page, collections and product pages after the checkout change `[M]`.

**What changed.** Meta's Help Centre states that, as of September 2025, Shops use website checkout: buyers are sent to the seller's own website to complete the purchase. The change affects checkout on Facebook and Instagram, post-purchase management in Commerce Manager (discontinued), the conversion locations and events available for Shops ads, and the ads reporting of checkout metrics on Meta `[M]`. A shop that has not moved must act (for example by setting a checkout URL in Commerce Manager) or the shop can become invisible `[M]`. Some Meta developer pages still describe the earlier model (Meta-processed payment, in-app offer redemption); the Help Centre statement and the developer page describing "all purchases happen on the website checkout" are the later ones `[M]`. Trade press and vendors give 2025-06 as the start, an end-of-August target and 4 September 2025 as the discontinuation date; the exact day is not in Meta's own text (section 3).

**Seller journey under website checkout.** (1) Set up a commerce account (choose Facebook or Instagram, link accounts, shipping options, return policy); (2) manage inventory in a catalog; (3) manage the checkout URL, since all purchases happen on the website checkout `[M]`.

**The checkout URL.** Meta calls an endpoint on the seller's site with a `products` query parameter holding `productId:quantity` pairs separated by commas (RFC 3986 escaped, for example `products=12345%3A3%2C23456%3A1`) and an optional `coupon` parameter. Product IDs must match the Meta catalog; products whose IDs contain a comma or a colon are not supported `[M]`. Validation: submit the URL in the checkout validation tool in Commerce Manager; test in a browser, then with the production URL in the tool, then with the shop in preview mode before making it visible `[M]`. Meta's page requirements: guest checkout, matching content IDs, products, quantities, final price and discounts shown, no second email opt-in, express payment methods, cart cleared on each call, out-of-stock items reported, and coupons applied if valid `[M]`. Tracking: `fbclid` is added to all outbound links; `cart_origin` is `facebook`, `instagram` or `meta_shops`; campaign UTM parameters pass through if the ad had them `[M]`. Multi-country checkout is not supported; for a localised catalog only the main feed is used `[M]`.

**Shops ads.** Ads that send people to the destination Meta predicts is most likely to convert (your website or your shop); API: `destination_type` `WEBSITE`, with a product set ID in `promoted_object` for catalog-based campaigns. They do not support collection format, catalog-based single image or video, or message-a-Page call-to-action buttons; carousel and Advantage+ creative for catalog are supported `[M]`. Delivery to a shop needs targeting in countries listed in the shop's `offsite_iab_checkout_enabled_countries` `[M]`.

Developer pages still list five Shops conversion events (`ADD_TO_WISHLIST`, `ADD_TO_CART`, `INITIATE_CHECKOUT`, `PURCHASE`, `VIEW_CONTENT`), but they describe the model from before the September 2025 move to website checkout; practitioners report that Shops ads now support only `PURCHASE` `[P]`. The "Website and shop" conversion location is likely removed: developer pages still list the `WEBSITE_AND_SHOP` destination type, practitioners report it gone, and it has not been seen in the product `[P]`. No Shops ads Help Centre page was found in the sources read for this knowledge base, and the creation flow has not been seen in an ad account `[M]`, `[P]`.

**Ratings and reviews** are available only for shops in the United States, Taiwan and Korea `[M]`. Commerce eligibility requires policy-compliant accounts, a supported country and accurate information; failure can remove access to Shops and commerce features `[M]`.

**Decision it drives.** Whether a business needs a Shop at all (for Instagram product tags and Shops ads it does) and what its checkout URL must accept.

**Common mistakes.** Treating developer pages describing Meta-processed payment as current; omitting `quantity_to_sell_on_facebook`; a checkout page that needs login or that ignores the `products` parameter; assuming Ads Manager still reports Meta purchases for shop checkouts.

Sources: T07-B official#F81–F83, F88–F92, F154, F179; official-dev-catalog#F68–F84, F106–F108, F113; official-dev-ads#F50–F56.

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

Sources: T07-B official#F73–F80, F172–F178; official-dev-ads#F57–F64, F91–F94; meta-ai#F47–F51 (AI answer).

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

Sources: T07-B official#F242–F254; official-dev-catalog#F85–F88, F101–F102; changelog#F13, F39.

### 2.11 Travel, automotive and real estate catalog ads: overview

These verticals use the same machinery with different item types, events and fields. Only the overview is documented in the sources read; no field specifications for each vertical were found in them.

| Vertical | Item type and catalog | Events | Notes |
|---|---|---|---|
| Travel (hotels, flights, destinations) | `HOTEL`, `HOTEL_ROOM`, `FLIGHT`, `DESTINATION`; catalog type Travel `[M]` | Search, ViewContent, InitiateCheckout, Purchase, with vertical-specific parameters; app SDK equivalents `fb_mobile_search`, `fb_mobile_content_view`, `fb_mobile_initiated_checkout`, `fb_mobile_purchase` `[M]` | Retargeting matches visitors to the properties, flights or destinations they viewed; prospecting reaches travellers at any planning stage; the same catalog serves both; "Define a broad audience" at ad-set level; location targeting means where people are now, not the destination. Meta's advice for a new campaign: optimise for clicks first with auto-bid, then after 3 to 4 days switch to purchases or InitiateCheckout `[M]` |
| Automotive | `VEHICLE`, `VEHICLE_OFFER`; catalog type Auto or Automotive (the naming differs between Meta pages) `[M]` | Pixel or SDK connected to the vehicle catalog | One feed or one per vehicle group; product sets group vehicles; an on-Facebook destination exists in the API `[M]` |
| Real estate | `HOME_LISTING`; Property catalog `[M]` | Cross-device intent signals | Partial-upload option updates only changed items; campaigns marketing housing must set the special ad category `HOUSING`, which restricts targeting `[M]` |

The Pixel can fill a product catalog but not a travel or automotive catalog; for those use a feed or the Batch API `[M]`. Manual product sets are not available for these types; use filters `[M]`.

**Hotel catalog migration.** Meta's partner guide gives a schedule: enhanced hotel catalog infrastructure on 9 July 2026 (new hotel catalogs created on it), asset cloning and ID mapping on 10 August 2026, and a legacy deprecation deadline of 10 February 2027 after which legacy catalog management is blocked. Legacy catalogs, sets and feeds are cloned with new IDs; existing ads keep legacy IDs until they expire; Ads Manager can show duplicate reporting for about 90 days after cutover. Whether the first two milestones happened is not confirmed by any later page `[M]`.

**Legacy Advantage+ shopping campaigns.** The staged retirement of the legacy types is described in [03-campaign-structure](03-campaign-structure.md); the catalog-specific points are these. At API v26.0 (29 July 2026) all edits and migration of the remaining legacy campaigns are blocked, and those still using the existing-customer budget cap are paused `[M]`. Legacy campaigns with more than 50 ads per ad set cannot be migrated at all `[M]`.

Sources: T07-B official#F184, F188, F191, F197–F204, F255–F263, F267–F282; official-dev-ads#F27–F29, F76–F81; official-dev-catalog#F9, F115–F119; changelog#F68–F69, F75.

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

Sources: T07-A practitioner#F57, F9, F25, F87; social#F1–F15.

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

Sources: T07-B practitioner#F18–F19, F22, F28–F29, F32, F85; youtube#F85, F110.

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

Sources: T07-B practitioner#F68–F69, F52, F94–F95, F71, F24, F88.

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

Sources: T07-B practitioner#F1–F3, F11–F12, F34, F39, F72; social#F36, F38.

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

Sources: T07-B practitioner#F14–F16, F20, F30–F31, F42–F51, F55, F63–F67, F70, F78, F80–F83, F96–F100.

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

Sources: T07-B official#F10–F11, F243; youtube#F3; practitioner#F38, F101, F103, F76.

### 3.7 Reported Meta announcements not confirmed on a Meta page

| Who and when | What is reported | Conditions | Relation |
|---|---|---|---|
| Trade press, Cannes Lions, 23 June 2026 | Meta said product data (title, price, availability, description) becomes the input AI uses to assemble ads across Sales campaigns; an end-to-end creative solution in limited testing | Meta statement as reported; no Meta page found in the sources read | Would make feed quality more important than 2.2 already implies |
| Trade press, 3 June 2026 | Meta Business Agent in WhatsApp, Messenger and Instagram can recommend catalog products and complete sales; Meta said more than 1 million businesses use it | Meta claim as reported | Not read on a Meta page |
| Trade press, March 2026 | Meta testing a Product Insights tool linking ads to SKU-level sales; an EMARKETER estimate cited about +18% for US retail media | Trade press | Not confirmed by Meta in the sources read |
| Agency (Digital Applied) | Meta's AI creative features default to opt-out enrolment, which needs an audit | Agency reading; Meta's terms not quoted | Policy status is in [13-policy-privacy](13-policy-privacy.md) |
| Trade press, March 2026 | Meta testing product set optimisation for retail media (SKUs grouped into sets); a tester reported up to 40% ROAS improvement | Vendor-biased | Meta's developer page lists PSO as generally available for RMN accounts, undated |

Sources: T07-B practitioner#F26, F33, F36, F37, F58–F59, F74, F104.

## 4. Field hypotheses (untested)

Each row is a hypothesis to test, not advice.

### 4.1 Social posts and creator videos `[S]`

The creator material in the sources was summarised by an AI notebook tool from videos, so every row also carries the risk of summary error. Shopify community threads are merchants' own reports.

| Who and when | Claim | How to test | Relation to Meta's statements |
|---|---|---|---|
| Creator tutorials | A match rate of 90% or more is needed for retargeting ads to fire accurately | Compare delivery and cost per result of an ad set at 85% and after fixing IDs to above 90% | Meta says "ideally above 90%" and states no delivery gate |
| Creator | Missing catalog items stop 60% of dynamic retargeting ads from delivering | Compare the share of unmatched events to the delivery of the ad set | No Meta source for the figure |
| Creator | A high match rate "enables" shops and the machine learning of dynamic ads | Not directly testable | No Meta page found says so |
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

Sources: T07-A youtube#F43–F56, F13; social#F13–F26; T07-B youtube#F18, F24, F85, F88, F101, F122; social#F29–F42.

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

Sources: T07-A meta-ai#F7–F13, F27, F31; T07-B meta-ai#F1–F5, F14–F19, F33–F51.

## 5. What is not known

**Meta does not publish (as far as the sources read for this knowledge base show):**
- A match rate below which catalog ad delivery stops or is limited. Only recommendations (75%, 90%) and programme targets exist.
- How the model chooses products for a person, and what weight each event type has.
- A catalog-specific learning threshold. The general rule (about 50 results in 7 days after a significant edit) and the Shops ads thresholds exist; nothing for catalog ad sets in particular.
- Rate limits for the Feed, Batch and Diagnostics APIs; the numeric limits of the Batch API come from the changelog only (30 MB, 5,000 items per request) and no reference page giving them was found.
- Hard caps on the number of products per catalog or of catalogs per business (only the one-million-per-feed recommendation and 800 variants per feed were found).
- Any test design for Meta's catalog-ad performance claims (3.6).
- A review turnaround for data-source approval beyond "typically a few days".
- Feed specifications for automotive, property and travel catalogs, and item-type reference pages for apps, articles, services and activities, which no source read for this knowledge base covers.
- Whether feed formats include XLSX (Help Centre) or not (developer reference).

**Conflicts between Meta's own pages that are not settled:**
- Whether `content_type` is optional (Help Centre) or required (developer FAQ). This module treats it as required in practice.
- Whether product-group events count toward the variant-level match rate (only merchant reports address it).
- Whether a Pixel or SDK connection is required (Meta's requirement list says yes; one vendor reading says "optional but recommended").
- The recommended feed cadence (daily replace plus frequent updates, or hourly update plus weekly or monthly replace).
- The number of additional images (10, 20 or 50), the units of the `rich_text_description` limit (characters or bytes), and the allowed `availability` and `condition` values.
- Whether the product video replaces the hero image when likely to improve cost per result, or is shown according to which the person is more likely to respond to.
- Whether Shops ads still support more than the Purchase event and whether a "Website and shop" destination remains in Ads Manager; no Shops ads Help Centre page was found in the sources read.
- Whether "Extended Audience Retargeting" and "Retailer custom audiences" are separate products.
- The exact day Meta ended checkout on Facebook and Instagram (end of August or 4 September 2025; Meta's text says September 2025).
- Item-level feed fields and types for media-title catalogs conflict (`price` as a string with currency versus an integer in the smallest unit; `tags` as an array versus a comma-separated string); check the Items Batch reference before writing.
- Unresolved naming: the automotive catalog type is called Auto in one page and Automotive in another.

**Waiting for verification:**
- Whether the 9 July and 10 August 2026 hotel catalog milestones were completed.
- Whether in-app checkout for ads (March 2026 reports) and virtual card numbers (June 2026 reports) launched.
- Whether Product Browsing was switched on for existing ads on 28 October 2026.
- The status of checkout-related Graph API endpoints after v26.0 (29 July 2026): only trade press addresses it.
- Offer ads (older format): no Help Centre page on them was found in the sources read; a search snippet said they were deprecated in 2021 (unverified).
- No controlled, independent comparison of Advantage+ catalog ads against manual product ads, prospecting against retargeting, or product-video against static creative exists in the sources read; all tests are vendor or single account.
- No independent measure of collaborative ads or promotions; the 4.6% promo-code lift and the Thailand case have no method or baseline.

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

## 7. Connects to

- [02-signals](02-signals.md): content IDs travel in Pixel and Conversions API events; match rate depends on that set-up and is separate from Event Match Quality.
- [03-campaign-structure](03-campaign-structure.md): Advantage+ sales campaigns use the catalog; the staged retirement of legacy Advantage+ shopping campaigns and the 50-ads limit apply here.
- [05-audiences](05-audiences.md): catalog retargeting and exclusions are custom-audience choices; Advantage+ audience turns detailed targeting into suggestions.
- [06-creative](06-creative.md): the creative tools in 2.7 are the catalog-specific part of creative; fatigue and testing rules carry over.
- [10-measurement](10-measurement.md): incrementality and attribution explain why reported retargeting ROAS and holdout lift differ (3.5).
- [11-diagnostics](11-diagnostics.md): the match-rate bands, the Diagnostics view and the delivery warnings are the first checks for a catalog campaign that does not deliver.
- [13-policy-privacy](13-policy-privacy.md): the product-feed policy review, Commerce Policies, and the AI-feature terms.
