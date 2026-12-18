# The maths of TikTok's bid strategies: what each one aims for, what limits it and what it trades away

Verified on: 2026-12-18 (TikTok Help Center pages read by web fetch on 2026-12-18, each dated by its own "last updated" line; the enumerations appendix and the ad group reference read in a browser on 2026-12-18; older TikTok facts from 2026-12-05 to 2026-12-17; textbook facts F1, F2, F3, F4, F5, F6, F7 and F8 (read for T-06) read for Meta's [bid-strategy page](../../meta/maths/bid-strategy-maths.md) on 2026-12-15 and 2026-12-16) · Card T-08 · Review: pending (the writer of this page is not its reviewer) · Tags: `[M]` TikTok's own pages, `[E]` ByteDance research, `[T]` cited textbook or peer-reviewed theory (source named, read), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every computed number is produced by [`examples/bid-strategies.py`](examples/bid-strategies.py), whose `--check` fails if a number, or a sentence that states an order or a comparison, disagrees with the script.

This page asks, for each bid strategy a TikTok advertiser can choose, three things: what it **aims for** (the objective), what **limits** it (the constraint), and what you **give up** by choosing it (the trade-off). It also settles two questions the modules left open: which strategy names are the same strategy, and whether **Bid Cap** still exists.

**Read this first: TikTok publishes no formula for any of its bid strategies.** The Help Center and developer pages say what each strategy aims for, what you enter and what it needs `[M]`. They give no objective function, no constraint and no bid rule. Every formula below is textbook theory `[T]` (Aggarwal, Badanidiyuru and Mehta, WINE 2019, and the optimisation textbooks and papers listed in section 9) or our own working `[I]`. A page that says "the platform solves this problem" is not claimed; each model is laid beside what TikTok states, and where the two agree the page says "agrees with", never "proves". The toy numbers are illustrative inputs, not a benchmark and not TikTok data.

**The Bid Cap answer, in short (dates are the pages' own "last updated" dates).** Bid Cap is defined in the Ads Manager glossary (November 2025) and named for the Click goal on the app promotion objective page (July 2025) `[M]` F9, F10, F11. The strategy pages read that are dated August and September 2026 do not name it (F12, F13), and it is not a value of the developer field `bid_type`, which has exactly two values, `BID_TYPE_CUSTOM` (called Cost Cap in Ads Manager) and `BID_TYPE_NO_BID` (called Maximum Delivery) `[M]` F14. No page says Bid Cap was removed, and no 2026 page read covers the Click goal of app install; Ads Manager itself was not read. Section 4.3 gives the table of pages and our reading.

## 1. The question this page answers

1. **Which names are the same strategy?** Maximum Delivery, Maximum Results, Lowest Cost and Highest Volume; Cost Cap and Target Cost per Result; Bid Cap. Section 4.2 sets out each name by page and date.
2. **What does each strategy maximise, what limits it, and what do you give up?** Section 4.4 writes the strategies as small optimisation problems and 4.5 to 4.8 take them one at a time: Maximum Results (and its Stabilized CPA Delivery mode), Cost Cap and Target Cost per Result, Bid Cap, and the two value options, Highest Value and Minimum ROAS.
3. **What do TikTok's pages say about changing a bid?** Section 4.9 gathers the bid-change figures that were scattered through the modules and says where pages differ.
4. **Which strategies do GMV Max and Smart+ use?** Section 4.10 answers only that; the maths of those campaign types belongs to a later card.

**The short answers (formulas are `[T]` or `[I]`; none is a TikTok statement):**

- Each strategy fixes an objective (most conversions, or most value) and then a limit: a budget, an average cost per conversion, a return floor, or a ceiling on each purchase. The strategies differ in which limit they add `[I]`.
- <!--c:sent_cc_avg-->With an average cap of 15.00 the toy buyer's average cost per conversion is 14.44, at or below the cap, yet the most expensive conversion it buys costs 20.00, above the cap: a cap on the average does not cap each purchase.<!--/c--> This agrees with TikTok saying actual CPA under Target Cost per Result can be slightly higher or lower than the target `[M]` F12, `[I]`.
- <!--c:sent_bc_cc-->At the same number 15.00, the per-auction cap wins 0.20 expected conversions and the average cap wins 0.45; the per-auction cap never pays more than 15.00 for a conversion (its highest is 10.00), while the average cap's highest is 20.00.<!--/c--> A per-auction cap wins no more conversions than an average cap at the same number in every case computed (Example 2) `[I]`.
- <!--c:sent_floor_order-->As the ROAS entered rises from 2.4 to 6.0, the expected value falls from 30.70 to 0.00 and the spend from 11.50 to 0.00; with no floor the value is 30.70, and no row has more.<!--/c--> TikTok warns that a Minimum ROAS set too high may stop delivery `[M]` F15.

## 2. The idea in plain words

**Every auction is an offer.** For each chance to show the ad there is a price to win it, and an expected result (a chance of a conversion, or a chance of a sale of a certain size). A bid strategy cannot change the price; it decides which offers to take `[I]`.

**A sensible buyer ranks the offers by value for money and buys down the list until something stops them.** What stops them is the strategy's limit. With only a budget, the budget runs out. With a cost target, buying further down the list would break the average. With a return floor, the next offer would pull the return under the floor `[I]`. The research literature gives near-optimal bids of a form that depends on value and on one multiplier per limit (section 4.4) `[T]` F7; that these buy "that list" is our summary `[I]`.

**A target on an average behaves like an average.** Buying cheap conversions first keeps the average low; each added conversion costs more than the one before; the buyer stops when the average, not the last purchase, reaches the target. So the last purchases can cost more than the target (Example 3) `[I]`.

**TikTok's pages use a different vocabulary from the maths.** TikTok calls the settings Maximum Results (no number), Target Cost per Result (an average cost you enter), and for value Highest Value (no number) and Minimum ROAS or Target ROAS (a return you enter) `[M]`. The maths calls these a budget-only problem, a problem with an average-cost limit, and a problem with a return limit.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| j | One auction, one chance to show the ad | no unit | `[T]` F6 |
| p_j | Price to win auction j | money | `[I]` |
| q_j | Expected conversions if auction j is won | conversions | `[I]` |
| w_j | Expected value if auction j is won, q_j times the value of one conversion | money | `[I]` |
| x_j | 1 if the buyer wins auction j, 0 if not | no unit | `[T]` F6 |
| B | Budget for the period | money | `[M]` for the budget being the limit of Maximum Results (F16), `[T]` for the model |
| T | The average cost per conversion you enter (Cost Cap, Target Cost per Result) | money per conversion | `[M]` F17, F18 |
| c | The per-auction cost ceiling of a Bid Cap | money per conversion | `[M]` for the glossary wording (F10), `[I]` for reading it as a ceiling on each auction |
| R | The ROAS you enter, revenue per money spent, so 3.0 means 3 of revenue per 1 spent | no unit | `[M]` F19, `[I]` for the ratio |
| λ_B, λ_T, λ_R | Multipliers (shadow prices) of the budget, cost and return limits: how much objective is gained per unit of each limit | objective per money | `[T]` F3, F5 |
| k | The threshold the multipliers produce: win auction j when p_j ÷ q_j is at most k | money per conversion | `[I]` |

Sources: F6, F3, F5, F16, F17, F18, F10, F19

## 4. The derivation, step by step

### 4.1 What TikTok states about each strategy

| Strategy, as the page names it `[M]` | What TikTok says it aims for | What you enter | What TikTok says limits it or goes wrong |
|---|---|---|---|
| Maximum Results (Maximum Delivery is an older name `[I]`, section 4.2) | The highest volume of conversions within your budget (F16); uses the ad group budget and no bid (F20, F21) | The budget; leave the target field blank (F22) | No target CPA, so CPA fluctuates (F23); more volatility in high competition (F24) |
| Stabilized CPA Delivery | A mode of Maximum Results that keeps daily CPA swings within a range at a relatively high spend (F25) | A daily budget only (F26) | Limited availability; no Click or Value-Based Optimization (F27) |
| Target Cost per Result (Cost Cap is an older name `[I]`, section 4.2) | Delivery toward the cost per action you set (F12); keeps the average at or below the amount (F28) | A target CPA (F18); set equal to your target CPA (F17) | Actual CPA can be slightly higher or lower than the target (F12); failing to spend usually means the bid is too low (F29) |
| Bid Cap (glossary, November 2025) | A maximum amount the system can spend to achieve a result (F9); you enter the maximum cost per result you will bid (F10) | A maximum cost per result | Not stated on any page read; see 4.3 |
| Highest Value | Fully spend the budget while bidding for the highest possible purchase value (F30) | The budget (F31) | ROAS may fall as cost rises (F32); daily cost per result may fluctuate (F33) |
| Minimum ROAS (Target ROAS in app VBO) | As many opportunities as possible while meeting or exceeding your minimum ROAS (F34) | A ROAS value (F19); app Target ROAS adds a target cost per result (F35) | Not guaranteed (F36); too high may stop delivery (F15); may not spend the full budget because it works at transaction level (F37) |

Sources: F16, F20, F21, F22, F23, F24, F25, F26, F27, F12, F28, F18, F17, F38, F29, F9, F10, F30, F31, F32, F33, F34, F19, F35, F36, F15, F37

### 4.2 Which names are the same strategy

The pages read use two names for the cost-target strategy and, for the no-target one, two names plus two terms (Lowest Cost, Highest Volume) that appear without a definition. By page and date, among the pages read `[M]`:

| Name | Where it appears | Page date |
|---|---|---|
| Maximum Delivery | Glossary entry, "does not require a bid" (F39); app promotion objective page, Install or AEO goals (F11); developer `BID_TYPE_NO_BID` (F14); the title of the Search campaign page (F13); the Maximum results note on the Available bidding strategies page (F12) | November 2025; July 2025; read 2026-12-18; August 2026; September 2026 |
| Maximum Results | Available bidding strategies page (F12); bidding interface (F22); the text of the Search campaign page (F13); Hybrid Bidding tips (F40); the CBO page (F41) | September 2026; August 2026; August 2026; September 2026; August 2026 |
| Lowest Cost, Highest Volume | Lists without a definition: Smart+ duplication (F42), the high-CPA page (F43), the Google Analytics page listing "lowest cost, maximum delivery or highest volume" side by side (F44) | pages read on 2026-12-05 (dates not recorded) |
| Cost Cap | Glossary (F39); app promotion objective page (F11); developer `BID_TYPE_CUSTOM` (F14) | November 2025; July 2025; read 2026-12-18 |
| Target Cost per Result | Available bidding strategies page (F12); bidding interface (F18); Search campaign page text (F13); AEO page (F45) | September 2026; August 2026; August 2026; August 2026 |

What the pages let us say:

- **Maximum Delivery and Maximum Results are one setting under two names** `[I]`. Two 2026 pages carry both names: the Available bidding strategies page (September 2026) lists Maximum Results and, in its Maximum results note, speaks of "the most results at the Maximum Delivery for that time period" (F12), and the Search campaign page (August 2026) has Maximum Delivery in its title and Maximum Results in its text (F13). The developer enumeration maps the no-bid value to Maximum Delivery and has no value for Maximum Results (F14). The glossary says Maximum Delivery needs no bid (F20), and the 2026 pages say a blank target field gives Maximum Results (F22, F13). A ByteDance paper (AdKDD 2026) on TikTok's advertising platform still says "max delivery and cost cap" `[E]` F46. No page read says "renamed" or gives a date for the change, so this is our reading, not a TikTok statement.
- **Cost Cap and Target Cost per Result are one setting under two names, the second being the newer on the pages dated August and September 2026** `[I]`. The developer page says `BID_TYPE_CUSTOM` is called Cost Cap in Ads Manager and its `bid_price` is "the average cost per result that you want to achieve (for Cost Cap)" (F14, F47); the 2026 pages use Target Cost per Result for the same field (F13). Module 04 called Target Cost per Result "the name in campaign budget optimization"; the pages dated August and September 2026 use it for ad group bidding, Search and Hybrid Bidding as well (F18, F13, F40), so on these pages it is the newer name and not a CBO-only name `[I]`.
- **Lowest Cost and Highest Volume are not settled.** They appear without a definition, and one page lists "lowest cost, maximum delivery or highest volume" as three items (F44). Module 04 treats them as one family; the pages read neither prove nor refute it.
- **Stabilized CPA Delivery is a mode of Maximum Results, not a separate strategy** `[M]` F25: you see it inside Maximum Results, where it is available (F26).

Sources: F39, F11, F14, F13, F12, F22, F18, F40, F41, F45, F42, F43, F44, F20, F47, F46, F25, F26

### 4.3 Does Bid Cap still exist?

| Source | Date (page's own, or read) | What it says about Bid Cap |
|---|---|---|
| New app promotion objective page | July 2025 | Click goal "uses Bid Cap"; Install and AEO use Cost Cap or Maximum Delivery; Value uses Highest Value or minROAS (F11, F48) |
| Ads Manager glossary | November 2025 | Defines Bid Cap, Cost Cap and Maximum Delivery; no entry for Target Cost per Result or Maximum Results (F39) |
| Available bidding strategies page | September 2026 | Lists two strategies, Target cost per result and Maximum Results; Bid Cap is not on it (F12) |
| Bidding interface and Search campaign page | August 2026 | A blank field gives Maximum Results, a value gives Target Cost per Result; no Bid Cap (F22, F13) |
| Developer enumerations appendix, `bid_type` | read 2026-12-18 | Exactly two values, `BID_TYPE_CUSTOM` (Cost Cap) and `BID_TYPE_NO_BID` (Maximum Delivery) (F14); T-02 read the same on 2026-12-17 (F49) |
| Ad group reference, `bid_type` and `bid_price` | read 2026-12-18 | `bid_price` is "the average cost per result that you want to achieve (for Cost Cap)"; no Bid Cap (F47) |

**What the evidence shows `[M]`.** Older pages define or use Bid Cap: the glossary (November 2025) and the app promotion objective page (July 2025, Click goal of app install). The 2026 strategy pages read do not name it: the Available bidding strategies page (September 2026) lists two strategies, and the Search campaign page and bidding interface (August 2026) cover Search and the target field. The developer `bid_type` list has two values and no Bid Cap. **What it does not show:** no page says Bid Cap was removed or renamed; no 2026 page read covers the Click goal of app install (the August 2026 app event optimization page covers AEO only); and Ads Manager was not read, so whether it still shows the name for Click goals is unknown.

**Our reading `[I]`.** Bid Cap is not a separate value in the API. A manual bid under `BID_TYPE_CUSTOM` billed per click needs `bid_price` (F50), and the app page bills Click as CPC (F11), so a per-click bid is the likeliest API form of what the app page calls Bid Cap; no page says so. For Click goals, check the label Ads Manager shows. Section 4.7 still works through the per-auction cap, because the maths shows what that rule does and how it differs from the average cap.

Sources: F11, F48, F39, F12, F22, F13, F14, F49, F47, F50

### 4.4 One model for the strategies `[T]` `[I]`

The theory papers write the bidder's job as: win the auctions that give the most total value while total spend stays inside limits that are affine (a sum of terms in the choices) `[T]` F6. In the notation above, with a 0-or-1 choice x_j per auction:

- **Maximum Results.** Maximise the sum of q_j · x_j, subject to the sum of p_j · x_j at most B.
- **Highest Value.** Maximise the sum of w_j · x_j, subject to the same budget limit.
- **Cost Cap and Target Cost per Result.** Maximise the sum of q_j · x_j, subject to the budget and to the sum of p_j · x_j at most T times the sum of q_j · x_j: the average cost of the conversions won is at most T. This is the target cost-per-acquisition constraint of the WINE 2019 paper `[T]` F6.
- **Minimum ROAS.** Maximise the sum of w_j · x_j, subject to the budget and to the sum of w_j · x_j at least R times the sum of p_j · x_j.
- **Per-auction cap (our model of Bid Cap).** Win auction j only if p_j ÷ q_j is at most c. There is no sum: the cap is a test on each auction.

All are our statement of the textbook problem for TikTok's setting `[I]`. TikTok does not say its system solves them.

**What the multipliers do.** Relaxing the 0-or-1 choice to a linear programme and attaching a multiplier to each limit, the optimal rule is a bid for each auction `[T]` F7: bid (value + sum of multiplier times the limit's per-auction amount) ÷ (sum of multipliers), and Theorem 1 of that paper says this bidding is near-optimal if and only if the auction is truthful: it gets at least the optimal value minus the value of 2|C| impressions and breaks each limit by at most 2|C| impressions, where |C| is the number of limits (F7). A multiplier is the shadow price of its limit, the gain from loosening it by one unit `[T]` F3, F5, and a limit that is not tight has a zero multiplier `[T]` F4. Writing out the Lagrangian for our notation gives, for each auction, a win rule of the form "win if p_j ÷ q_j is at most k" `[I]`:

- Budget only: k = 1 ÷ λ_B. The strategy buys the auctions with the lowest price per conversion until the budget runs out.
- Budget and average cost T: k = (1 + λ_T · T) ÷ (λ_B + λ_T). In the usual case where the cost limit is tight and λ_B · T is below 1, k is above T, because the cheap auctions give slack that pays for dearer ones (from k − T = (1 − λ_B · T) ÷ (λ_B + λ_T)).
- Return floor R (win if w_j ÷ p_j is at least k′): k′ = (λ_B + λ_R · R) ÷ (1 + λ_R). A higher R raises k′.

So **every strategy below is a rule for choosing one number k**, and the choice of k decides which auctions are won `[I]`. For budget-only pacing with a multiplier that is updated as money is spent, the same theory gives the bid value ÷ (1 + μ) `[T]` F8; pacing is in the [auction and pacing page](auction-pacing.md). Two cautions. The theorem needs a truthful auction, and TikTok does not say which auction rule it uses (module 01 section 2.1; F51, F52). And the multipliers are not known in advance; in practice they are estimated and adjusted as spending proceeds `[T]` F1. The toy below finds the exact best set by trying every subset, so it does not depend on those estimates.

**The toy auctions.** Eight auctions with illustrative inputs. The last two columns are computed.

<!--table:auctions-->
| Auction | Price to win | Expected conversions if won | Value of a conversion | Price per conversion (price ÷ conversions) | Value per money spent |
|---|---|---|---|---|---|
| A | 2.00 | 0.20 | $30 | 10.00 | 3.00 |
| B | 2.50 | 0.15 | $30 | 16.67 | 1.80 |
| C | 2.00 | 0.10 | $90 | 20.00 | 4.50 |
| D | 3.00 | 0.12 | $30 | 25.00 | 1.20 |
| E | 2.00 | 0.06 | $120 | 33.33 | 3.60 |
| F | 2.50 | 0.05 | $30 | 50.00 | 0.60 |
| G | 3.00 | 0.04 | $100 | 75.00 | 1.33 |
| H | 2.00 | 0.02 | $30 | 100.00 | 0.30 |
<!--/table-->

Sources: F6, F7, F3, F5, F4, F1, F8, F51, F52

### 4.5 Maximum Results (and Stabilized CPA Delivery)

**Aims for `[M]`:** the highest volume of conversions within the budget (F16). **Limit:** the budget, the only number you enter `[M]` F22. **Platform's part:** TikTok does not say how it chooses bids; it says CPA is not targeted and so fluctuates (F23).

**Model `[I]`:** budget-only problem, k = 1 ÷ λ_B. In the toy, <!--c:sent_mr_order-->Maximum Results in this toy buys the auctions with the lowest price per conversion (A, B, C, D, E); the highest price per conversion it buys, 33.33, is below the lowest it leaves (50.00).<!--/c--> The first row of the volume table in section 5 shows it.

**Trade-off `[M]` `[I]`.** You get the most volume the budget can buy and no promise on cost: TikTok says CPA fluctuates and rises when scaling, "no cost controls" (F53); raising the budget raises cost per result (F54); an unreasonably high budget gives high CPA (F43). In the model, a larger B pushes k up and buys worse auctions `[I]`.

**Stabilized CPA Delivery `[M]`.** A limited-availability mode of Maximum Results that holds daily CPA swings inside a range and works better as the budget grows (F25, F55); right after a budget increase its cost is relatively lower than Maximum Results for a few days (F56); it takes a daily budget only (F26). TikTok states no range, no rule and no objective; the maths of the stabilising is not stated, and we do not derive it.

Sources: F16, F22, F23, F53, F54, F43, F25, F55, F56, F26

### 4.6 Cost Cap and Target Cost per Result

**Aims for `[M]`:** delivery toward the cost per action you set (F12), keeping the average at or below it (F28); the daily figure varies while the average stays near the bid (F57). **You enter:** the target CPA, set equal to your target CPA for conversion campaigns (F17). **Limit:** the average cost, as well as the budget. **Platform's part:** the glossary says it "gives the system an average cost per result that it tries to achieve" (F58), and the developer `bid_price` is the average cost per result you want (F47).

**Two TikTok statements that look different.** One sentence says the average is kept "at or below" the amount (F28); another says the actual CPA can be "slightly higher or lower than the target CPA" (F12); the library's fact words the second as "above or below" (F38). Both are on the Available bidding strategies page and TikTok does not reconcile them. In the model an average-cost limit gives exactly this: the average is at most T and a single purchase can cost more (section 1 and Example 3). So the two statements agree under the average reading, where "at or below" is about the average and not each purchase `[I]`.

**Trade-off `[M]` `[I]`.** If T is below what winning auctions cost, few auctions qualify and the budget is left unspent: TikTok says failing to spend usually means the bid is too low (F29), and a low Target Cost per Result bid leads to insufficient delivery in Smart+ App (F59). If T is high enough, the limit does not bind and the result equals Maximum Results (see the high-number rows of Example 2). TikTok's advice follows the same shape: raise the bid by at least 20% when budget use is low (F60), and keep the budget at least 10 times the bid (F61).

Sources: F12, F28, F57, F17, F58, F47, F38, F29, F62, F60, F61

### 4.7 Bid Cap: what a per-auction ceiling would do

**What TikTok states `[M]`.** "A maximum amount the system can spend to achieve a specific result", where you enter the maximum cost per result you will bid (F9, F10). Module 21 reads this as a ceiling on each result (F48). The wording could also describe a cap on the bid per click for a Click goal; the glossary does not say, and the Cost Cap entry is separate (F58).

**Model `[I]`.** A per-auction ceiling c: win auction j only if p_j ÷ q_j is at most c. There is no multiplier; the ceiling is itself the threshold, k = c. It differs from Cost Cap, where the threshold k is above T when the limit is tight.

**What follows.** <!--c:sent_bc_cc-->At the same number 15.00, the per-auction cap wins 0.20 expected conversions and the average cap wins 0.45; the per-auction cap never pays more than 15.00 for a conversion (its highest is 10.00), while the average cap's highest is 20.00.<!--/c--> <!--c:sent_bc_same-->At 40.00 the two give the same expected conversions.<!--/c--> <!--c:sent_nobind-->At 40.00 the won set (A, B, C, D, E) is the same under both caps and under no number at all, because the budget of 12.00 runs out first.<!--/c-->

**Trade-off `[I]`.** A per-auction ceiling gives certainty about the worst purchase and gives up volume; it is what module 21 describes when it warns, as our reasoning, that a cap below the market price leaves the budget unspent `[I]`. The decision rule in module 21 (start with Maximum Delivery, consider a cap when you know an acceptable cost) is our reasoning, not TikTok's `[I]`.

Sources: F9, F10, F48, F58

### 4.8 Highest Value and Minimum ROAS

**Aims for `[M]`:** Highest Value fully spends the budget while bidding for the highest possible purchase value (F30); Minimum ROAS aims for as many opportunities as possible while meeting or exceeding your minimum ROAS (F34); the web VBO page says Minimum ROAS gives more control over purchase value than Highest Value (F63). **You enter `[M]`:** for Highest Value, the budget (F31); for Minimum ROAS, a ROAS bid; Highest Value is what you get when the ROAS box is empty (F64). In the developer API, `deep_bid_type` is `VO_HIGHEST_VALUE` ("bid without cost cap or ROAS goal") or `VO_MIN_ROAS` ("bid with a ROAS goal"), valid only when `optimization_goal` is `VALUE` (F65, F66), and `roas_bid` ranges 0.01 to 10 for in-app ad revenue, 0.01 to 20 for Product Shopping Ads from TikTok Shop and 0.01 to 1,000 otherwise (F67). `VO_MIN` (a cost cap for value optimisation) is marked deprecated (F65).

**Same enum, two names `[I]`.** App VBO calls the ROAS strategy Target ROAS and asks for a target cost per result and a Day 0 or Day 7 ROAS (F35, F68); web VBO calls it Minimum ROAS. The developer field has one ROAS value, `VO_MIN_ROAS`, whose Day 0 or Day 7 window is set by `vbo_window` (F68); we read the two names as one enum under two labels, but no page says so. TikTok describes the control differently: app Target ROAS keeps actual cost per result or ROAS "around or lower than the bid" (F69); web Minimum ROAS "aims to stay above", not guaranteed (F36).

**Models `[I]`.** Highest Value is the budget-only problem on w_j; Minimum ROAS adds the return limit. A higher R tightens it. <!--c:sent_hv_mr-->On the same budget, optimising for value gives 30.70 of expected value from 0.55 conversions; optimising for conversions gives 0.63 conversions worth 30.30.<!--/c--> This is the volume-against-value trade in the model. TikTok states only that ROAS may fall as cost rises under Highest Value (F32) and that it suits advertisers who want to scale with a flexible KPI (F70).

**How to set the Minimum ROAS number: TikTok's pages disagree on the rule `[M]`.**
- The Help Center pages say to base it on the actual ROAS of the past 7 days for the same market and goal (F71, F72, F73). None of them gives a percentage. The tips page (February 2025) and the Gross Revenue page (February 2025) were read on 2026-12-18.
- One TikTok blog page, published on 26 June 2022 with no later update date, says to enter about 80% of that ROAS (F74, F75).
- Module 00 gave the 80% without its date and module 04 gave no rule; both now state this set. The 80% is the older and the only source of a percentage; the newer Help Center pages give the past-7-day figure and not the 80%. A relatively low ROAS bid helps an ad group pass the learning phase faster (F76); if unsure, use Highest Value (F77).

**What the 80% rule does in the toy `[I]`.** With an illustrative last-7-day ROAS of 3.0, 80% gives a floor of 2.4. <!--c:sent_80-->A floor of 2.4 (80% of 3.0) buys 30.70 of expected value; a floor equal to the last seven days' ROAS, 3.0, buys 26.70: the lower floor wins more.<!--/c--> <!--c:sent_stop-->At a floor of 6.0 no auction in the toy set returns that much, so nothing is bought and the whole budget of 12.00 is left.<!--/c--> The toy matches TikTok's warning that a floor set too high may stop delivery (F15); it does not test the 80% as a rule for any real account.

Sources: F30, F34, F63, F31, F64, F65, F66, F67, F35, F68, F69, F36, F32, F70, F71, F72, F73, F74, F75, F76, F77, F15

### 4.9 Changing a bid: the figures and where pages differ

TikTok's pages give these limits on bid changes, each for its own campaign type `[M]`:

<!--table:steps-->
| Rule (TikTok page, date) | Step | Steps to at least double the bid | Days between changes | Days to at least double (2 days before each change) |
|---|---|---|---|---|
| AEO bid during the learning phase (App event optimization page, August 2026) | 10% | 8 | not stated | not stated |
| Smart+ Web bid after the first 7 days (Smart+ Web page, April 2025) | 15% | 5 | 2 | 10 |
| Gross Revenue bid after 3 days (Gross Revenue page, February 2025) | 20% | 4 | 2 | 8 |
| Target Cost per Result, low budget use: raise by at least (bidding best practices, August 2026) | 20% | 4 | not stated | not stated |
| AEO later adjustments never above (App event optimization page, August 2026) | 50% | 2 | not stated | not stated |
<!--/table-->

(F78, F79, F80, F73, F60). The "Steps to double" columns are our arithmetic `[I]`, counting 2 days before each change where a cadence is stated. <!--c:sent_steps-->On the stated cadence of one change every 2 days, counting 2 days before each change, doubling a bid takes 10 days with the Smart+ Web step of 15% and 8 days with the Gross Revenue step of 20%; the 10% step needs 8 changes, and a single 50% change does not double a bid but 2 do.<!--/c-->

Other bid rules on the pages `[M]`:
- Web VBO: keep each campaign budget edit within 50% and wait for another 20 campaign conversions or one day after each adjustment (Web VBO tips, February 2025) (F81, F72); the Budget best practices page (August 2026) says to keep the budget within 50% of the previous budget after learning (F82); the 2022 blog says to change one thing at a time and budget or bid by 20% at a time after three days (F83).
- Do not lower a Target Cost per Result bid at once when CPA misses the target on Reach and Video views; a drop in bid brings a drastic spending drop, and starting high does better than starting low and rising (F84, F85).
- Do not raise a bid during the day to more than 5 times the bid at the start of that day, and keep the ad group daily budget at least 20 times the bid (F86, F87).
- In Smart+ bid protection, more than 2 manual bid changes count as a negative operation for Mini Dramas and Games, and any manual bid change voids that day's credit for Sales (F88, F89).

**Where pages differ `[M]`.** The 10% (during learning), 15% (every 2 days), 20% and 50% limits belong to different campaign types and page dates: an app event bid, a Smart+ Web bid, a Gross Revenue bid, and a budget. No page says which applies to a campaign type it does not mention, and none reconciles "at least 20%" (a minimum step to raise a Target Cost per Result bid when budget use is low, August 2026 page) with "no more than 20%" (a maximum step, February 2025 page and the 2022 blog). The two statements are about different directions of change on different campaign types; the pages read do not settle it. When unsure, the smaller figure is the safer step `[I]`. Budget-step figures are in the [learning-phase page](learning-phase-stats.md).

**An unstated detail, with a toy.** When Hybrid Bidding switches Maximum Results to Target Cost per Result, the bid is "the average CPA the ad group achieved in the past 3 days", after at least 5 conversions and 3 days (F40, F90, F91). TikTok does not say how the average is taken (F40). <!--c:sent_hybrid-->Total spend over total conversions gives 25.56; the mean of the three daily CPAs gives 26.67, which is higher than the pooled figure by 1.11. TikTok's page does not say which one it means.<!--/c--> The two differ whenever daily volumes differ `[I]`.

Sources: F78, F79, F80, F73, F60, F81, F72, F83, F84, F85, F86, F87, F88, F89, F40, F90, F91

### 4.10 Which strategy do GMV Max and Smart+ use?

Only this, since the next card owns their maths.
- **Smart+ web (upgraded).** Goals Click, Conversion and Landing page view take `BID_TYPE_CUSTOM` (Cost Cap) or `BID_TYPE_NO_BID` (Maximum Delivery); the Value goal takes `VO_HIGHEST_VALUE` or `VO_MIN_ROAS` with `bid_type` `BID_TYPE_NO_BID`; the cost cap or Minimum ROAS options need a daily budget; with a campaign budget every ad group shares one bid type and one target (F92, F93, F94). The Smart+ Android bidding strategies are Target Cost per Result and Maximum Results (F95); a Smart+ duplication page read on 2026-12-05 lists Lowest Cost and Cost Cap with a daily budget (F42).
- **GMV Max.** The create request takes `roas_bid` (the ROI target) and a budget recommended by a bid-recommend call, and the create example uses `deep_bid_type` `VO_MIN_ROAS` (F96, F97, F98); LIVE GMV Max requires a ROI target (F99). So GMV Max uses the ROAS strategy of 4.8, `[M]`.
- **Campaign budget optimisation.** Offers Maximum Results or Target Cost per Result, and `bid_type` must match the first ad group (F41, F100).

Sources: F92, F93, F94, F42, F96, F97, F98, F99, F41, F100

## 5. Worked examples

All inputs are illustrative inputs, not a benchmark and not TikTok data, except the bid-protection figures, which are TikTok's own worked examples. Every number below is computed by the script.

### Example 1. The eight auctions and the budget

The auctions are in section 4.4. Their prices add up to <!--c:total_price-->19.00<!--/c--> for <!--c:n_auctions-->8<!--/c--> auctions, and the budget is <!--c:budget-->12.00<!--/c-->, so the budget binds.

### Example 2. Maximum Results, Cost Cap and Bid Cap on one budget

Each row is the exact best choice of auctions under the limits, found by trying every subset. "Cost Cap (average)" limits the average cost per conversion to the number entered; "Bid Cap (every auction)" is our model of a per-auction ceiling, section 4.7.

<!--table:volume-->
| Model of the strategy | Number entered | Auctions won | Spend | Expected conversions | Average cost per conversion | Highest price per conversion won | Budget left unspent |
|---|---|---|---|---|---|---|---|
| Maximum Results | none | A, B, C, D, E | 11.50 | 0.63 | 18.25 | 33.33 | 0.50 |
| Cost Cap (average) | 15.00 | A, B, C | 6.50 | 0.45 | 14.44 | 20.00 | 5.50 |
| Cost Cap (average) | 20.00 | A, B, C, D, E | 11.50 | 0.63 | 18.25 | 33.33 | 0.50 |
| Cost Cap (average) | 40.00 | A, B, C, D, E | 11.50 | 0.63 | 18.25 | 33.33 | 0.50 |
| Bid Cap (every auction) | 15.00 | A | 2.00 | 0.20 | 10.00 | 10.00 | 10.00 |
| Bid Cap (every auction) | 20.00 | A, B, C | 6.50 | 0.45 | 14.44 | 20.00 | 5.50 |
| Bid Cap (every auction) | 40.00 | A, B, C, D, E | 11.50 | 0.63 | 18.25 | 33.33 | 0.50 |
<!--/table-->

### Example 3. What the table says

- Maximum Results wins <!--c:mr_won-->A, B, C, D, E<!--/c--> for <!--c:mr_conv-->0.63<!--/c--> expected conversions at an average of <!--c:mr_avg-->18.25<!--/c-->.
- With an average cap of <!--c:cc_lo_cap-->15.00<!--/c--> <!--c:cc_lo_unspent-->5.50<!--/c--> of the budget is left unspent; the average is <!--c:cc_lo_avg-->14.44<!--/c--> and the dearest conversion bought costs <!--c:cc_lo_top-->20.00<!--/c-->.
- <!--c:sent_cc_avg-->With an average cap of 15.00 the toy buyer's average cost per conversion is 14.44, at or below the cap, yet the most expensive conversion it buys costs 20.00, above the cap: a cap on the average does not cap each purchase.<!--/c-->
- <!--c:sent_bc_cc-->At the same number 15.00, the per-auction cap wins 0.20 expected conversions and the average cap wins 0.45; the per-auction cap never pays more than 15.00 for a conversion (its highest is 10.00), while the average cap's highest is 20.00.<!--/c-->
- <!--c:sent_nobind-->At 40.00 the won set (A, B, C, D, E) is the same under both caps and under no number at all, because the budget of 12.00 runs out first.<!--/c-->

### Example 4. Highest Value and Minimum ROAS on the same budget

<!--table:value-->
| Model of the strategy | ROAS entered | Auctions won | Spend | Expected value | ROAS reached | Budget left unspent |
|---|---|---|---|---|---|---|
| Highest Value | none | A, B, C, E, G | 11.50 | 30.70 | 2.67 | 0.50 |
| Minimum ROAS | 2.4 | A, B, C, E, G | 11.50 | 30.70 | 2.67 | 0.50 |
| Minimum ROAS | 3.0 | A, B, C, E | 8.50 | 26.70 | 3.14 | 3.50 |
| Minimum ROAS | 4.5 | C | 2.00 | 9.00 | 4.50 | 10.00 |
| Minimum ROAS | 6.0 | none | 0.00 | 0.00 | none | 12.00 |
<!--/table-->

- <!--c:sent_floor_order-->As the ROAS entered rises from 2.4 to 6.0, the expected value falls from 30.70 to 0.00 and the spend from 11.50 to 0.00; with no floor the value is 30.70, and no row has more.<!--/c-->
- <!--c:sent_hv_mr-->On the same budget, optimising for value gives 30.70 of expected value from 0.55 conversions; optimising for conversions gives 0.63 conversions worth 30.30.<!--/c-->
- Illustrative last-7-day ROAS <!--c:last7-->3.0<!--/c-->, times the 80% rule, gives a floor of <!--c:roas80-->2.4<!--/c-->. <!--c:sent_80-->A floor of 2.4 (80% of 3.0) buys 30.70 of expected value; a floor equal to the last seven days' ROAS, 3.0, buys 26.70: the lower floor wins more.<!--/c-->

### Example 5. How fast can a bid be changed?

<!--table:steps-->
| Rule (TikTok page, date) | Step | Steps to at least double the bid | Days between changes | Days to at least double (2 days before each change) |
|---|---|---|---|---|
| AEO bid during the learning phase (App event optimization page, August 2026) | 10% | 8 | not stated | not stated |
| Smart+ Web bid after the first 7 days (Smart+ Web page, April 2025) | 15% | 5 | 2 | 10 |
| Gross Revenue bid after 3 days (Gross Revenue page, February 2025) | 20% | 4 | 2 | 8 |
| Target Cost per Result, low budget use: raise by at least (bidding best practices, August 2026) | 20% | 4 | not stated | not stated |
| AEO later adjustments never above (App event optimization page, August 2026) | 50% | 2 | not stated | not stated |
<!--/table-->

<!--c:sent_steps-->On the stated cadence of one change every 2 days, counting 2 days before each change, doubling a bid takes 10 days with the Smart+ Web step of 15% and 8 days with the Gross Revenue step of 20%; the 10% step needs 8 changes, and a single 50% change does not double a bid but 2 do.<!--/c-->

### Example 6. Two ways to average three days of CPA

Illustrative inputs for the Hybrid Bidding switch (at least 5 conversions and 3 days):

<!--table:hybrid-->
| Day | Spend | Conversions | CPA |
|---|---|---|---|
| Day 1 | 60.00 | 2 | 30.00 |
| Day 2 | 80.00 | 4 | 20.00 |
| Day 3 | 90.00 | 3 | 30.00 |
| Three days together | 230.00 | 9 | 25.56 (total spend ÷ total conversions) |
<!--/table-->

<!--c:sent_hybrid-->Total spend over total conversions gives 25.56; the mean of the three daily CPAs gives 26.67, which is higher than the pooled figure by 1.11. TikTok's page does not say which one it means.<!--/c-->

### Example 7. TikTok's own bid-protection examples, recomputed

TikTok's bid protection credits part of the gap when cost runs above the bid. The inputs and the stated credits are TikTok's; the formula column is our reading of the pages' sentences (credit = spend − 1.2 × bid × conversions for Target Cost per Result, F101; spend − conversion value ÷ ROAS bid for ROAS, F102, F103; the Incentive offer page's Cost Cap example, F104) `[I]`. The 1.2 appears in the Target Cost per Result credit and not in the ROAS or Incentive Cost Cap credits, so it is not a universal factor. A ratio above <!--c:buffer-->1.2<!--/c--> is the stated eligibility (F105); TikTok's own figure for the <!--c:bp_roas_bid-->0.8<!--/c--> example is <!--c:bp_ratio_round-->1.3<!--/c-->, a rounded value (F106). The Incentive offer page (May 2026) gives the ROAS credit as expected spend minus actual spend (F107, F108) and works its example as in the table (F109).

<!--table:protect-->
| Page | TikTok's inputs | Spend ÷ expected spend | Credit by our formula | Credit TikTok states |
|---|---|---|---|---|
| Smart+ Sales page | Target Cost per Result 10.00; spend 500.00; 25 conversions | 2.0 | 200.00 | 200.00 |
| Smart+ App installs page | Target Cost per Result 10.00; spend 500.00; 25 conversions | 2.0 | 200.00 | 200.00 |
| Smart+ App installs page | ROAS bid 0.8; value 60.00; spend 100.00 | 1.33 | 25.00 | 25.00 |
| Incentive offer page | Cost Cap 10.00; actual CPA 18.00; 25 conversions | 1.8 | 200.00 | 200.00 |
<!--/table-->

<!--c:sent_ip-->In the Incentive offer page's ROAS example (ROAS bid 2.0, conversion value 100.00, actual spend 80.00) expected spend is 50.00, which is below actual spend, so 'actual minus expected' gives a credit of 30.00, while the page's own wording 'expected spend minus actual spend' would give a negative amount.<!--/c-->

## 6. What TikTok states, what is standard theory, and what is not stated

### 6.1 What TikTok states `[M]`

- Names and dates of the strategies, what you enter, what each aims for and what it warns of: section 4.1 and 4.2.
- Bid Cap: defined in the glossary (November 2025) and used for the Click goal of app install (July 2025); not named on the 2026 strategy pages read; not a `bid_type` value; no page says it was removed (section 4.3).
- `bid_type` has two values; `deep_bid_type` has `VO_HIGHEST_VALUE` and `VO_MIN_ROAS` for value optimisation; `roas_bid` has stated ranges (F14, F65, F67).
- Bid-change limits by campaign type (section 4.9) and the bid protection examples (Example 7).
- Where TikTok's own pages disagree: "at or below" against "slightly above or below" (F28, F38); the 80% rule on one 2022 blog page against the past-7-day figure without a percentage on Help Center pages of February 2025; Catalog Sales listed as a supported objective on pages of August and September 2026 and among "sunset" objectives on the page on copying a campaign of November 2025, a list that also names app install and conversion, which other pages keep as current objectives; the page does not define sunset and no page read gives a date for Catalog Sales (F110); the sign of the credit on the Incentive offer page (Example 7).

### 6.2 What is standard theory `[T]`

- A bidder chooses auctions to maximise total value under affine limits on spend, and the constraints that matter are a budget and a target cost per acquisition or return (F6).
- With multipliers, the bid is the value plus multiplier terms, divided by the sum of the multipliers, and it is near-optimal (loses at most the value of 2 impressions per limit) if and only if the auction is truthful (F7); for budget-only pacing the bid is the value divided by 1 plus the multiplier (F8).
- A multiplier is a shadow price, and a limit that is not tight has a zero multiplier (F3, F4, F5).
- Bid control combines budget pacing and the return limit in practice (F1, F2).

### 6.3 What is our inference or arithmetic `[I]`

- Reading each strategy as the optimisation problem of 4.4; the threshold k; the per-auction cap as a model of Bid Cap.
- That Maximum Delivery and Maximum Results, and Cost Cap and Target Cost per Result, are one setting each under an old and a new name.
- That a Bid Cap for Click goals is likeliest a per-click manual bid; that app Target ROAS and web Minimum ROAS share one API value.
- Every number in sections 4.5 to 4.9 and section 5.

### 6.4 What TikTok does not state (in the pages read)

- Any objective function, constraint or bid rule for any strategy; whether the auction is truthful.
- That Maximum Delivery was renamed Maximum Results, or Cost Cap renamed Target Cost per Result, or on what date.
- Whether Ads Manager still shows Bid Cap; what replaced it, if anything.
- Whether Lowest Cost and Highest Volume are the same as Maximum Results.
- The range Stabilized CPA Delivery keeps, and how it does it.
- Why 80%, or why 10%, 15% or 20%; which bid-change limit applies to a campaign type a page does not name.
- How the Hybrid Bidding "average CPA of the past 3 days" is taken.
- Which Catalog Sales objective pages are current; no sunset date was found.

## 7. What this means in practice

Only where a source supports the action; the reasoning is marked `[I]`.

1. **Use the names on the page you are reading.** The strategy pages dated August and September 2026 name Maximum Results and Target Cost per Result `[M]` F12; Maximum Delivery and Cost Cap still appear on the developer pages and the glossary, and we read them as the same settings `[I]`.
2. **Check the label for Click goals.** The 2026 strategy pages read do not name Bid Cap and the API has no value for it, but no page says it was removed and Ads Manager was not read (section 4.3) `[I]`.
3. **A target is an average.** Judge a Target Cost per Result campaign on its average over several days, not on each purchase (F57), and expect the dearest purchases to cost more than the target (Example 3) `[M]` `[I]`.
4. **A ROAS floor too high may stop delivery.** Start from the past 7 days' ROAS (F71); the 80% figure is the 2022 blog's; if unsure use Highest Value (F77) `[M]`.
5. **Change a bid in small steps and not too often.** Use the figure for your campaign type in 4.9; when unsure, the smaller one `[M]` `[I]`.
6. **Raise a cost-target bid, rather than cutting it, when spend is low.** TikTok says to raise it by at least 20% when budget use is low (F60) `[M]`.

## 8. Connects to

- [01 System model](../01-system-model.md) section 2.2: the strategies in the auction.
- [04 Bidding and budget](../04-bidding-budget.md) sections 2.1 to 2.4 and 2.8: strategy tables, Cost Cap, value-based optimisation and bid-change figures.
- [00 Foundations](../00-foundations.md) section 2.6: value-based optimisation and the minimum ROAS bid.
- [08 Leads](../08-leads.md), [09 App](../09-app.md) and [21 Traffic and engagement](../21-traffic-engagement.md): the strategies by objective.
- [Auction ranking, price, pacing and budget allocation](auction-pacing.md): pacing and the daily budget; [Statistics of the learning phase](learning-phase-stats.md): thresholds and budget steps.
- [Limits and rules reference](../reference/limits.md) and [Settings reference](../reference/settings.md): bid ranges, billing events and enums.
- Counterparts: [Meta bid strategies](../../meta/maths/bid-strategy-maths.md), [Google bid strategies](../../google/maths/bid-strategies.md).

## 9. Sources

TikTok Help Center pages read by web fetch on 2026-12-18, each with its own "last updated" date: Available bidding strategies (September 2026), Ads Manager glossary (November 2025), new app promotion objective (July 2025), About Stabilized CPA Delivery (August 2026), the Search campaign Maximum Delivery page (August 2026), bidding interface (August 2026), best practices for bidding strategies (August 2026), App event optimization bid strategies (August 2026), Smart+ Web best practices (April 2025), web VBO tips (February 2025), VBO bidding strategies compared (March 2025), Gross Revenue best practices (February 2025), avoid suspicious behaviors (August 2026), Hybrid Bidding tips (September 2026), copy a campaign (November 2025), CBO (August 2026), catalog ads (October 2026) and the 2022 blog page. Developer pages read in a browser on 2026-12-18: the enumerations appendix and the ad group reference (read-only, no account page opened). Older TikTok facts were read from 2026-12-04 to 2026-12-17.

Textbook and theory: Aggarwal, Badanidiyuru and Mehta, "Autobidding with Constraints", WINE 2019 (F6, F7); Balseiro, Lu and Mirrokni, Operations Research 71(1), 2023 (F2, F8); Balseiro and co-authors, "A Field Guide for Pacing Budget and ROS Constraints", ICML 2024 (F1); Boyd and Vandenberghe, Convex Optimization (F3, F4, F5). The textbook facts were read for Meta's page and reused with their ids.

Not read: any Ads Manager screen (no account page was opened); other developer pages; the Help Center pages behind facts reused from earlier cards (read 2026-12-05 to 2026-12-17).

Look up a fact number in `tiktok/research/source-maps/maths-bid-strategies.json`.

Sources: F12, F39, F11, F14, F6
