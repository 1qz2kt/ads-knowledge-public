# 25 — Admin and billing

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module covers the money and paperwork behind every campaign: how an ad account is funded, charged, taxed, limited and kept in good standing. It sits beside the delivery and diagnostic modules, because many "my ads stopped" problems turn out to be billing problems.
**Read first:** [01 — How delivery works](01-system-model.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose how to fund an ad account and say when each choice is charged.
- Tell a budget, a payment threshold and the different spending limits apart, and say what each one does when reached.
- Explain why Ads Manager, a receipt and a bank statement show different amounts.
- Work out whether tax is added to your charges and what to put on the account to change that.
- Follow the steps for business verification and for recovering from a failed payment.

## 1. The idea in plain words

Imagine you hire a taxi that keeps driving until you tell it to stop. Someone has to pay the fare, and the driver wants to be sure you can. Running ads on Meta works the same way. Ads start spending as soon as they deliver, so before anything else Meta needs to know where the money will come from.

You attach a card, a bank account or a similar payment method to the ad account. Then you pick a style. In the first style, ads run first and Meta collects from your card in instalments once the unpaid amount grows big enough. In the second, you load money in advance, and ads simply pause when it runs out. In the third, a business that Meta trusts spends first and gets a monthly bill with time to pay.

On top of that sit several different "stop signs". Some you set yourself: a budget on a campaign, a cap on one campaign, a cap on the whole account. Others Meta sets for you, such as a daily limit that grows as you build a good record. Beginners often mix these up and then wonder why ads stopped, or why a charge arrived when nothing seemed to stop.

Then there are the numbers. The amount you see in Ads Manager, the amount on a receipt and the amount on your bank statement can all be different on the same day. Taxes may be added depending on the country on the account and whether you gave a tax number. Tax rules differ a lot from country to country.

Finally there is trust. Meta may ask a business to prove it is real, with a registered name, an address and official documents. If a payment fails or something looks wrong with the account, ads can stop, and you need to know the order in which to fix things.

Why care? Because money problems stop ads silently, the fixes are usually simple once you know which control caused the stop, and a few settings made early (the right funding style, a sensible limit, a tax number, a verified business) prevent most of the pain later.

### Key terms used in this module

- [**payment method**](14-glossary.md#payment-method): the card, bank account, PayPal login or similar thing attached to an ad account so Meta can take money. Only an admin of the ad account can manage it. [M]
- [**funding source**](14-glossary.md#funding-source): where the money for ads comes from. It can be a payment method charged after you spend, a balance you load first, or a credit arrangement billed later. [I]
- [**payment threshold**](14-glossary.md#payment-threshold): the amount of spend that can build up before Meta charges your automatic payment method. It decides when you are charged, not how much you may spend, and ads keep running when it is reached. [M]
- [**spending limit**](14-glossary.md#spending-limit): the general name used here for any cap that stops spend, such as an account, campaign or daily limit. [I]
- [**account spending limit**](14-glossary.md#account-spending-limit): a lifetime cap on what an ad account can spend across all campaigns, set by an admin. When it is reached, all ads pause. [M]
- [**campaign spending limit**](14-glossary.md#campaign-spending-limit): an adjustable cap on the total one campaign can spend. When it is reached, every ad set and ad in that campaign stops. [M]
- [**prepaid balance**](14-glossary.md#prepaid-balance): money you load into the account before spending (also called available funds). There is no payment threshold, and ads pause when the money runs out. [M]
- [**line of credit**](14-glossary.md#line-of-credit): an arrangement that lets an eligible business spend first and pay later by monthly invoice; the credit limit is the most unpaid spend allowed at any time. [M]
- [**invoice**](14-glossary.md#invoice): the monthly bill issued under a line of credit, due within 30 calendar days of its issue date. [M]
- [**VAT**](14-glossary.md#vat): value-added tax, a tax on goods and services that sellers add to the price. Whether and how it applies depends on the country in the account's Sold-to address and on tax numbers given. [M]
- [**business verification**](14-glossary.md#business-verification): the check that a business is the legal entity it says it is, needed for certain advertising, developer, billing and spending features. [M]
- [**organisation confirmation**](14-glossary.md#organisation-confirmation): the confirmation step for issue or political ad disclaimers, using documents with the organisation's legal name, address and EIN when automatic confirmation fails. [M]
- [**account quality**](14-glossary.md#account-quality): the area in Meta's tools that shows the health of an ad account and its assets, with any notices about problems. [A]
- [**disabled account**](14-glossary.md#disabled-account): an ad account Meta has switched off so that it cannot run ads. Failed payments can lead to this. [A]

## 2. Mechanics

### 2.1 How Meta charges and when

Running ads costs money, and Meta collects that money in one of three broad ways. Understanding which way your ad account uses is the first step, because the way decides when you are charged, whether ads can stop for lack of money, and which limits apply to you.

#### Funding source and payment method

A [**payment method**](14-glossary.md#payment-method) is the card, bank account, PayPal login or similar instrument that is attached to an ad account so Meta can take money from it. A [**funding source**](14-glossary.md#funding-source) is the wider idea: where the money for the ads comes from. It can be a payment method that Meta charges after you spend (automatic billing), a balance you load before you spend (available funds, also called a [**prepaid balance**](14-glossary.md#prepaid-balance)), or a credit arrangement that is billed later (a [**line of credit**](14-glossary.md#line-of-credit), covered in 2.5). [I]

Billing information for an ad account sits in the Billing section of Meta Ads Manager [M]. Billing is reached from All tools in Ads Manager [M]. In the Instagram app, the route is For professionals, then Ads payments, then Billing and payments, where you see any balance left from earlier ads and how much you have spent [M]. Meta's pages note that this help content may not match accounts that are part of a test of a new billing and payments experience [M].

| Funding arrangement | When Meta takes the money | Payment threshold applies? |
|---|---|---|
| Automatic billing (card, PayPal and similar) | Each time spend reaches the payment threshold, or on the monthly bill date, whichever comes first [M] | Yes [M] |
| Direct debit (online banking) | Not by threshold [M] | No [M] |
| Manual payment method / available funds (prepaid) | You add money first; ads pause when funds run out [M] | No [M] |
| Monthly invoicing (line of credit) | An invoice is issued and due within 30 calendar days (see 2.5) [M] | Not used while a line of credit is in place [M] |

Sources: F20, F22, F28, F36–F39, F41, F45, F46, F56, F214, F256, F260

#### The payment threshold

The [**payment threshold**](14-glossary.md#payment-threshold) is the amount of spend that can build up before Meta charges your automatic payment method [M]. Think of it as a tab: ads run first, the unpaid total grows, and when it reaches the threshold Meta charges the card for it. With payment thresholds, Meta charges the payment method each time spending reaches the threshold [M]. The threshold therefore decides when you are charged. It does not decide how much you may spend in total, and it is not the same thing as an [**account spending limit**](14-glossary.md#account-spending-limit) (2.3) [M].

Why the system works this way: collecting in instalments keeps the unpaid amount Meta carries for any one advertiser small. A new advertiser has little payment history, so Meta starts every advertiser with an initial threshold and reviews it over time [M]. The threshold rises automatically after successful payments [M] and can go up or down depending on the account's payment history and adherence to Meta's terms [M]. [I] on the reason; the pages state the rule, not the motive.

How to read and change it:
- The threshold is edited with the pencil icon next to "When you'll pay" in the Current balance section [M].
- An advertiser can set a maximum payment threshold to cap automatic payments [M].
- Raising the threshold needs Meta's approval [M].
- In India, automatic billing thresholds may vary because of the Reserve Bank of India (RBI) eMandate rules (see 2.7) [M].
- Accounts paying with available funds cannot set a payment threshold [M]. Direct debit and manual payment methods have no threshold [M].
- Advertisers who disagree with billing or spending options can ask for a review through support in Business Support Home [M].

Meta does not publish the starting threshold amount or the amount by which it rises (see "What is not known").

Sources: F15–F21, F33, F56–F59, F95

#### Billing date, grace period and what keeps running

Without Pay now (below), you are charged when the payment threshold or the monthly bill date is reached [M]. So a quiet account can be charged on its bill date even though it never reached the threshold. [I]

Reaching the threshold does not stop ads. Ads keep running after the payment threshold is reached [M], and the outstanding amount is charged on the billing date [M]. Meta uses account data to decide whether an advertiser gets a grace period after reaching the threshold and how long it lasts [M]. Only budgets, spending limits and available funds can pause ads; passing the payment threshold does not [M]. A failed payment is a different matter and is covered in 2.11.

Worked example (illustrative numbers). [I] Suppose the threshold is USD 250 and you spend USD 80 a day.
1. Day 1 ends with USD 80 owed, day 2 with USD 160, day 3 with USD 240. No charge yet.
2. During day 4 the owed amount passes USD 250 and Meta charges the card for the outstanding amount, which can be slightly above USD 250.
3. Over a 30-day month you spend about USD 2,400. At USD 250 per charge that is about 9 threshold charges, with roughly USD 150 left over that is collected on the monthly bill date.

Meta's own scale example: USD 100,000 of spend with a USD 1,000 threshold means 100 separate charges [M]. Several charges can occur in one day, up to the daily spending limit [M].

Sources: F28, F31, F54, F55, F57, F179, F205, F206

#### How tax interacts with the threshold

Where VAT (value-added tax, see 2.6) is added to ad charges, it is added on top. Meta's VAT pages say this does not make the billing threshold arrive sooner, but total charges may exceed the threshold amount [M]. Example: with a threshold of 2,000,000 VND (Vietnamese dong) and 10% VAT, the charge when ad spend reaches the threshold is 2,200,000 VND, which is above the threshold. [I] One Vietnam summary instead says that VAT counts towards billing thresholds [M]; Meta's pages disagree on this point (see "What is not known").

Sources: F13, F14, F53, F282

#### Pay now: paying early

Pay now lets you pay for ads at any time before the payment threshold is reached [M]. Steps:
1. A default payment method must already be on file [M]. Only an admin of the ad account can use Pay now [M].
2. In Payment settings, click Pay now next to Amount due [M]. The option is hidden when no amount is due [M].
3. The selected payment method is charged at once; the change can take up to five minutes to show [M].
4. A receipt for the payment appears in the Billing section and is emailed to the ad account's email address [M].

Manual payment methods do not use these steps; you add money to the manual account balance instead [M]. Each payment appears as a transaction in the Billing section [M], and the View all button opens the full payment history [M].

Sources: F27–F30, F34, F42, F89–F93

#### What a charge covers

A receipt for each payment shows the amount, the reason billed and the campaigns and results behind it [M]. It shows the actual clicks or impressions you are charged for, and these are shown on the receipt, not in Ads Manager [M]. A detailed breakdown of Meta ad charges is in the Billing section of Meta Ads Manager [M]. For Instagram ads, the advertiser is never charged more than the budget that was set [M]. Why numbers differ between Ads Manager, receipts and bank statements is in 2.4.

Sources: F24, F35, F40, F47, F232

#### Common mistakes
- Treating the threshold as a spending cap. It only times the charge; budgets and spending limits cap spend [M].
- Expecting ads to stop the moment the threshold is reached. They keep running [M].
- Setting up direct debit or prepaid funding and then looking for a threshold setting. Those set-ups have none [M].

Sources: F20, F33, F54, F56, F205

### 2.2 Payment methods and how to pay

#### Methods that exist

| Method | What the pages say | Conditions |
|---|---|---|
| Credit or debit card | Card details can be added at the end of ad creation (Instagram) [M]. A card must be verified and authorised for recurring transactions before automatic billing [M] | Number of ad accounts per card is limited (see evidence) |
| American Express | Can be the default payment method only on accounts using automatic billing [M]. Accepted in 41 listed currencies, including US dollars, euros, yen and Vietnamese dong [M] | To use it in a currency other than US dollars, the ad account billing address must be outside the United States and Canada [M] |
| PayPal | For Instagram ads, sign in to PayPal from the Instagram app [M] | Automatic-billing method [M] |
| Direct debit (online banking) | Select Online banking when adding a payment method and follow the verification steps [M] | See the rules below |
| Manual methods (prepaid, available funds) | Add money to the manual account balance [M]. Vietnam example: VNPay is listed as a local manual method, and local manual methods set the account to available funds, not automatic billing [M] | No bank-account option appears with a manual method and prepaid balance [M] |
| Boleto bank transfer (Brazil) | Email the portfolio ID, amount and confirmation to payment@meta.com [M] | Brazil |
| Monthly invoicing / line of credit | See 2.5 | Eligibility set by Meta |
| Auto-pay for invoices | Can pay invoices by direct debit from a linked bank account where available [M] | Where available |

Meta also says a variety of international payment options can be linked to the ad account [M]. Only an admin of the ad account can manage its payment methods [M].

Sources: F25, F26, F36, F43, F87–F89, F94, F96, F98, F99, F110, F111, F113, F286, F372

#### Direct debit rules

1. Direct debit must be an accepted payment option for Meta ads in your country [M]. Adding a bank account is not available in every country at present [M].
2. The ad account must be set up for automatic billing [M].
3. A bank account cannot be added while the ad account has unsettled charges [M]. If there is an unpaid balance, add a different payment method first, then use Pay now to settle it [M].
4. A newly added bank account must be verified before it can pay for ads [M].
5. To change bank accounts, add the new one as a new payment method; processing may take 3–4 days [M]. During that time a credit card or PayPal (automatic-billing methods) can be added [M].
6. Direct debit accounts have no payment threshold [M].

Sources: F36–F38, F97, F100–F104, F234

#### Adding, changing and removing a method

Instagram ad payment methods can be added, edited or removed at any time, according to Meta's "Manage ad payment options" page [M]. A practitioner quoting the Meta Help Centre gives a stricter removal rule (see Evidence). The practitioner rule was not found on the pages read, so the two sources are not reconciled here. If a Facebook Page is linked to the Instagram business account, the ad account is used for Page ads [M].

#### Currency and fees

Currency conversion matters when the payment method is in a different currency from the ad account. The payment provider may charge a small processing fee when the ad account currency differs from the default method's currency [M]. The provider may also charge international or exchange-rate fees on out-of-country purchases [M], or a small processing fee when payments go to a foreign entity [M]. The provider, not Meta, sets these fees; questions about them go to the bank or default payment provider [M] (see 2.4 and 2.7).

Sources: F23, F49, F109, F112, F243, F366

### 2.3 Budgets, spending limits and prepaid balance

Five different "ceilings" exist, and mixing them up is the most common source of confusion. Budgets are explained in module 04; this section compares them with the limits that sit on top of them.

#### The comparison

| Control | Who sets it | What it limits | What happens at the limit |
|---|---|---|---|
| Budget (daily or lifetime, at campaign or ad set level) | You [M] | The maximum you are willing to spend on that campaign or ad set [M] | Delivery for that budget stops (see module 04) |
| [**Campaign spending limit**](14-glossary.md#campaign-spending-limit) | You [M] | An adjustable maximum on the total one campaign can spend [M] | All ad sets and ads in the campaign stop; you get a notification [M] |
| [**Account spending limit**](14-glossary.md#account-spending-limit) | An ad account admin [M] | A flexible lifetime cap on total spending across all campaigns [M] | All ads pause and the account stops spending [M] |
| Daily spending limit | Meta [M] | The most the account can spend per day [M] | Ads pause and resume when it resets (below) [M] |
| [**Payment threshold**](14-glossary.md#payment-threshold) | Meta, with an optional maximum you set [M] | When you are charged, not how much you can spend [M] | A charge; ads keep running [M] |
| Prepaid balance limits (stored balance limit, daily top-up limit) | Meta [M] | How much prepaid money can be held and added per day [M] | You cannot add more until it resets or you spend [M] |

Ads typically run until the maximum budget or one of the spending limits is reached, whichever is lower [M]. Ads never run beyond the daily spending limit or any account spending limit set by an admin [M]. A budget can be one total for a campaign or separate budgets per ad set [M]. You control most spending and budget amounts, but Meta sets the daily spending limit and the prepaid balance limits [M]. A generic umbrella term, [**spending limit**](14-glossary.md#spending-limit), is used on this page for any of the caps above that stop spend.

Sources: F155, F156, F157, F178, F183, F190, F191, F195, F198, F203, F204, F205

#### Account spending limit in detail

An account spending limit is a lifetime cap on the total amount an ad account can spend across all running campaigns, counted from the time you set it [M]. Setting one does not change delivery or performance by itself [M]. When spending reaches it, all ads pause and the account stops spending [M].

Setting rules:
- Only an ad account admin can create one [M]. An ad account that pays from available funds cannot set one [M].
- Changes, including creating one, take about 15 minutes to take effect [M].
- A spending limit cannot be set below the amount already spent [M]. The limit's estimate counts only spending since it was created or last changed, and excludes ad spend before that [M]. The two statements are given as Meta words them; the pages do not explain how they fit together (see "What is not known").
- Spending towards the limit is lifetime and does not reset automatically at the end of the month [M]. Some accounts have an option to reset it automatically on the first of every month, alongside the manual lifetime reset [M].

Steps on a computer: [M]
1. Open Payment settings.
2. In the Account spending limit section, click Options.
3. Click Set limit and enter the amount.
4. Click Done.

Worked example (illustrative). [I] You create a limit of USD 5,000 on a day when the account has already spent USD 1,200 in total. Under Meta's wording, the estimate starts from the moment you set it, so ads pause after USD 5,000 of new spend (not USD 3,800). Meta's own examples: a USD 100 limit matched to a monthly budget pauses all ads once USD 100 is spent [M]. If you reset the amount spent, it returns to USD 0 in about 15 minutes and the limit stays the same [M].

Where it shows and what it drives: a real-time estimate of spending towards the limit is shown in Payment settings [M]. Limit history can be viewed in Meta Ads Manager [M]. Eligible advertisers can get experimentally proven limit recommendations through opportunity score [M].

Sources: F131–F135, F137, F138, F141–F142, F147–F149, F152–F154, F161–F171, F198–F200

#### Resuming ads after the limit is hit

After reaching the limit, ads pause. To continue, do one of these: change the limit, remove it, or reset the amount spent to USD 0 [M]. Details:
- Changing or removing: in Payment settings; after removing, ads restart in about 15 minutes [M].
- Resetting: only an ad account admin can reset the amount spent [M]. If nothing has been spent towards the limit, the reset option is not available [M]. If a limit entry is invalid, enter a higher limit or reset to USD 0 [M].
- If a campaign, ad set or ad cannot be turned back on, try resetting the amount spent [M].
- If ads stop before the account limit, the cause may be Meta's daily spending limit [M].

Sources: F136, F138, F140, F143, F145, F146, F172, F174, F230, F235, F236

#### Campaign spending limit in detail

A campaign spending limit is an adjustable cap on the total a campaign can spend [M]. It does not affect ad delivery until it is reached [M]. When reached it stops all ad sets and ads in the campaign [M], and you receive a notification [M]. Example from Meta: a limit of USD 35 stops all ad sets and ads once spend reaches USD 35 [M]. To keep advertising, edit or remove the limit [M]. It is under Show more options in the Campaign details section of Ads Manager [M]; use the Edit button next to the Campaign spending limit field [M]. Removals are saved in about 15 minutes [M]. With Advantage+ campaign budget enabled, campaign lifetime budgets replace campaign spending limits [M]. If ads stop delivering, check whether a campaign or account spending limit was reached [M].

Sources: F156, F158, F175, F176, F180–F189, F195–F197

#### Daily spending limit

Meta sets a daily spending limit for most advertisers, based on advertising and payment history [M]. It usually rises automatically when the advertiser follows Meta's Advertising Standards and spends up to or near it [M]. A daily budget can be set higher than the daily limit; spend rises as the limit adjusts [M]. It resets every day, separately from the account spending limit [M]. When reached, ads pause and resume the next day when the limit resets, which Meta's page describes as at 12:00 or 00:00 in the ad account's time zone [M].

Sources: F136, F173, F192–F194, F224, F442

#### Prepaid balance (available funds)

A [**prepaid balance**](14-glossary.md#prepaid-balance) is money you load into the account before spending. On accounts set up for available funds there is no payment threshold and ads pause when the funds run out [M]. Accounts with both available funds and automatic billing use the funds first, then charge the payment method [M]. Meta sets two limits: the stored balance limit (the most prepaid money the account can hold at any time) [M] and the daily top-up limit (the most that can be added per day) [M]. After reaching the daily top-up limit, wait until it resets at 00:00 in the ad account's time zone [M]. Accounts that pay from available funds cannot set an account spending limit [M].

Sources: F20, F116, F131, F144, F191, F201, F202, F214

#### Common mistakes
- Setting an account limit equal to the monthly budget and forgetting the amount spent does not reset by itself each month [M].
- Raising a budget while an account or campaign limit is lower: ads still stop at the lower figure [M].
- Looking for an account spending limit on a prepaid account [M].

Sources: F150, F170, F203

### 2.4 Why amounts differ between places

Spend appears in at least four places, and each is measured differently.

| Where | What it shows | Why it can differ |
|---|---|---|
| Ads Manager, Account overview | An estimate of amount spent [M] | Ad results can take up to 48 hours to process [M] |
| Receipt (for each transaction) | Amount, reason billed, campaigns and the actual clicks or impressions charged [M] | Click and impression counts can differ from Ads Manager [M] |
| Payment activity in Billing | Payment date, method, amount and status; the settings page shows the three most recent transactions [M] | Transactions awaiting debit show a Processing status [M] |
| Bank or card statement | The amount your provider recorded | Provider fees, currency differences and billing thresholds [M] |

How to read each:
1. To find ad charges on a desktop: open Billing & payments in Meta Ads Manager, click Payment activity and choose a time frame [M]. Transaction details include the ID, date, amount, method and status [M].
2. Only some transaction types, such as credit card transactions, show a reference number in the Payment method column [M].
3. The account spending limit estimate counts only spending since the limit was created or last changed [M].
4. Bank statement charges can be slightly higher than the billing summary because of fees added by the payment provider [M]. Statement and billing summary can also differ when a billing threshold is in place [M].
5. If a voided charge is still on the statement after 3 to 5 working days, ask the bank why it was not removed [M].

Worked example (illustrative). [I] Ads Manager shows USD 1,350 spent this month. With a USD 500 threshold, Meta has made two charges (USD 1,000 in total). The remaining USD 350 is owed but not yet charged, so Billing shows USD 1,000 in charges and a balance of USD 350, and the bank statement shows USD 1,000 plus any provider fees.

Sources: F46, F48–F50, F85, F86, F152, F225–F229, F231, F232, F233, F238, F239, F242, F243

### 2.5 Invoicing and credit lines

#### What monthly invoicing is

A [**line of credit**](14-glossary.md#line-of-credit) for monthly invoicing lets you spend first and pay an [**invoice**](14-glossary.md#invoice) later. The credit limit is the maximum unpaid ad spend allowed on the line at any time [M]. Meta states that the limit is not a form of credit or financing [M]. Meta uses account data to decide whether a business can use monthly invoicing or net 30 billing [M]. The page applies only to advertisers eligible for monthly invoicing [M].

- Monthly invoices are due within 30 calendar days of the issue date [M].
- By default each ad account gets its own invoice every month; invoice groups let several ad accounts share one consolidated invoice [M].
- A line of credit can be shared with partner businesses or agencies as their default payment method [M]. For the monthly invoicing option, the portfolio must be linked to a line of credit you own, not a shared one [M].
- Without a monthly invoicing line, accounts are billed automatically each time the payment threshold is reached [M].
- If the full line of credit is spent, ads pause [M]. They can pause before an invoice is generated once the line is used up [M]. Paying invoices early frees credit because the unpaid balance goes down [M].

Worked example (illustrative). [I] Credit limit USD 10,000, unpaid spend USD 9,000: available credit USD 1,000. Paying USD 4,000 early lowers the unpaid balance to USD 5,000 and available credit rises to USD 5,000.

Sources: F248, F253–F263, F268, F274, F260

#### Requesting a higher credit limit

1. Only finance editors on the business portfolio that owns the line can request an increase [M].
2. In Meta Business Suite open Billing and payments, then Lines of credit, then Request increase [M].
3. Provide an annual income statement and balance sheet, or the last three bank statements [M].
4. Meta reviews the request and emails an update within 1 to 3 working days [M]. Status is under Credit lines, then Credit applications, in Billing and payments [M].

Sources: F32, F264–F267

#### Invoice and campaign report

Creating one needs access to view or manage finance for the business portfolio [M]. Choose "Invoice and campaign" in the Report type drop-down, then select the invoice breakdown and campaign breakdown criteria before creating the report [M].

Sources: F269–F271

#### Tax on invoices

Advertisers supported by the local in-country sales team who pay by monthly invoicing follow separate monthly-invoicing tax guidance [M]. Examples: in India, TDS (tax deducted at source) does not appear on the invoice; the advertiser must pay it to the government and give Meta a TDS certificate [M]. For credit card self-served advertisers, VAT appears as a separate line on the invoice [M]. Meta cannot issue a VAT invoice through Kyrgyzstan's electronic invoice system [M]. Laos taxpayer identification details are included on the VAT invoice Meta issues [M]. Vietnam: see 2.6.

Sources: F249–F252, F273

#### How to apply

Meta decides invoicing eligibility from account data. A practitioner describes an application route through Payment Settings in Meta Business Suite. Meta's pages read do not confirm that route, and the "Authorisations and verifications" tab is where eligible advertisers apply for cryptocurrency ads, not invoicing [M]. See "What is not known".

Sources: F274, F281

### 2.6 Taxes and VAT

[**VAT**](14-glossary.md#vat) (value-added tax) is a tax on the sale of goods and services that sellers add to the price. Whether tax applies to a Meta ads purchase depends on the country in the ad account's Sold-to address [M]. Meta does not give tax advice; ask a tax advisor or the local tax authority [M].

#### General patterns

- Often, VAT is added unless the buyer gives a valid tax ID or confirms business use [M]. Where a buyer must "reverse charge" (self-assess), Meta does not add VAT and the buyer reports and pays it to the tax authority [M].
- In many countries VAT is added only when no valid tax number is on the account (see the table). In Vietnam, a tax code shown on receipts may help a registered buyer recover VAT [M].
- With available funds (prepaid), VAT is applied when the account is funded [M].
- VAT is added on top of ad charges [M], for business or personal purchases in the countries that apply it unconditionally [M].
- Advertisers with several ad accounts must complete validation (Vietnam) for each account they own [M].

Sources: F13, F52, F287, F321, F345, F360, F414

#### Table by region (as of December 2026)

| Region | Rule | Date or condition |
|---|---|---|
| Ireland (Sold-to) | VAT at local rate when Sold-by is Meta Platforms Ireland Limited, business or personal [M] | |
| EU/UK business advertisers (Belgium, Denmark, France, Germany, Netherlands, Norway, Spain, Sweden, Poland, UK) | Where receipts come from Meta's local office, VAT is added; VAT-registered buyers will probably be able to recover it [M]. Where sold by Meta Platforms Ireland LTD, Meta does not add VAT and business buyers self-assess at the local rate [M] | Private non-business purchases have VAT added at the local rate [M] |
| India | GST and TDS at the local rate [M] | |
| Australia | GST added regardless of business or personal use (sold by Facebook Australia) [M] | |
| New Zealand | GST charged regardless of registration (sold by Facebook New Zealand); buyers may need to self-assess under reverse charge [M] | |
| United States | Sales tax only where the buyer's address is in certain states that tax advertising services [M] | |
| Canada (Quebec) | Advertisers in Quebec may also owe Quebec sales tax [M] | |
| New Caledonia | GCT applies only when the buyer has not indicated business advertising [M] | |
| Mexico | VAT charged regardless of VAT registration [M] | |
| Colombia | Only when the NIT is not added [M] | |
| Chile | Only when no RUT is added to the ad or WhatsApp Business account and the buyer has not indicated being a Chilean VAT registrant [M] | |
| Peru | When no 11-digit RUC starting with 20 is added [M] | |
| Suriname | Only when no fiscal identification number is added [M] | |
| Turkey | Only when no valid Turkish VAT ID is on the account [M] | |
| Saudi Arabia | Only when no tax identification number is added [M] | |
| UAE | Only when no TRN is added [M] | |
| Egypt | When the TRN and UIN are not added [M] | |
| Bangladesh | When no Business Identification Number is added [M] | |
| Nepal | Buyers with a business declaration and PAN pay VAT under reverse charge [M] | |
| Thailand | Only when no VAT ID is added [M] | |
| Cambodia | When no valid VAT TIN is provided; also when payment does not come from a bank account under the registered business name or Meta cannot verify the bank details [M] | |
| Philippines | 12% VAT when no valid BIR-issued TIN is provided; businesses in the Philippines or VAT-registered there reverse charge and remit 12% themselves; paid VAT may be claimed as input VAT credits if conditions are met [M] | From 2 June 2025 |
| South Korea | VAT charged regardless of business registration (Facebook Korea) [M]; for Meta Platforms Ireland sales, added if not for business or the business is not VAT registered [M]; VAT-registered Korean buyers should add their Business Registration Number [M] | |
| Ukraine | Private entrepreneurs who did not add a VAT ID are charged VAT [M] | |
| Belarus | When no Belarusian VAT ID is on the account and the buyer is not a self-accounting legal entity [M] | |
| Uzbekistan | When no VAT ID is on the account and the buyer is not an Uzbek legal entity [M] | |
| Moldova | Unless the buyer has confirmed business advertising [M] | From 1 October 2020 |
| Georgia | Unless the buyer confirms business advertising [M] | From October 2021 |
| Tajikistan | Unless the buyer confirms being a legal entity, individual entrepreneur or permanent institution [M] | From June 2021 |
| Kazakhstan | Unless the buyer confirms being a Kazakh legal entity [M] | From January 2022 |
| Benin | VAT on WhatsApp Business services when no IFU is added [M] | From 1 November 2023 |
| Tanzania | VAT when no VAT Registration Number is added; WhatsApp Business services when no VAT ID is added [M] | WhatsApp from 1 December 2023 |
| Mauritius | 15% VAT (Sold-to Mauritius) [M] | From 1 March 2026 |
| Congo Brazzaville | 18% VAT [M] | From 1 July 2026 |
| Morocco | 20% VAT when no TIN is added and the checkbox is not ticked [M] | From 1 October 2026 |
| Botswana | 14% VAT when no VAT registration number is added [M] | From 1 October 2026 |
| Azerbaijan | Meta says it is completing VAT registration; advertisers are asked to update their Tax ID; once applicable, 18% VAT will be added with no valid Tax ID [M] | Not yet applicable as stated |
| Taiwan | Individuals without a BAN will later be charged 5% VAT; start date to be announced in advance [M] | Announced, not dated |
| Vietnam | See below | From 1 July 2025: 10% |

Ads targeting Russia are currently paused [M] (see 2.10).

Sources: F8–F13, F83, F84, F288–F345, F434, F473

#### Vietnam in detail

Meta adds VAT when the Sold To country is Vietnam. The rate on digital services rose from 5% to 10% from 1 July 2025 [M], for business or personal use [M]. Self-served advertisers paying by credit card are charged 10% VAT [M]. VAT is added whenever ads are charged [M].

- Tax code (TIN): not required to run ads [M]. It is added in Payment settings; a registered VAT payer who provides it sees it on receipts, which may help recover VAT [M].
- Validation: only validated organisations or enterprises that pay VAT by the deduction method may report and remit VAT and CIT directly [M]. Validated organisations and enterprises are not charged 10% VAT by Meta on ad billings [M]. To validate, enter the registered business name and tax code in Billing and payments; they must match the business registration document [M]. Without the document, Meta cannot validate the advertiser and keeps charging VAT [M].
- Monthly invoicing, registered organisations: Meta does not charge VAT on digital advertising sales [M]. The organisation must self-assess and pay FCT-VAT (foreign contractor tax) to the tax authority [M]; the rate was 5% before 1 July 2025 and is 10% after [M]. Example: on a VND 100,000,000 invoice, FCT-VAT is VND 5,000,000 at the old rate and VND 10,000,000 at the new rate. [I]
- Prepaid: VAT is applied at the local rate when the account is funded [M]. The pages do not state whether the funded amount includes or excludes VAT.
- Invoices: Meta Platforms Ireland Limited issues commercial invoices that include VAT and comply with Circular 80 [M]. The page says that despite the new Circular 20, current tax treatment is unchanged [M].
- Example (illustrative): charge of VND 2,000,000 plus 10% VAT of VND 200,000 gives VND 2,200,000. [I]

Sources: F13, F51, F52, F115, F272, F282, F318–F322, F351–F363

#### Where tax shows

VAT appears as a separate line on invoices for credit card self-served advertisers [M]; receipts show the tax code where given [M]; and transactions appear in Billing [M].

Sources: F273, F321

#### Common mistakes
- Assuming no tax because the business is registered: in several countries the tax ID must be on the account [M].
- Mixing up "Sold-to" address with company location [M].

Sources: F287, F298–F306

### 2.7 Regional payment rules

India (RBI e-mandate). For automatic billing on a recurring credit or debit card for ad accounts whose legal entity is Meta India, only cards from banks and payment network processors that support recurring transactions under the RBI e-mandate rules are accepted [M]. Before adding a new card, check that the bank supports e-mandate [M]. Details:
- The card must be verified and authorised for recurring transactions [M]. Meta asks for a one-time permission to set up recurring charges [M].
- The INR 3 verification charge must be authenticated with a one-time password from the bank [M] and is refunded to the card, usually taking a few days to appear [M].
- After verification the card is charged when the billing threshold is reached, with a maximum of INR 5,000 or INR 15,000 per billing transaction [M].
- The bank sends a pre-debit notification at least 24 hours before each card transaction [M]. Transactions awaiting debit show as Processing [M].
- Accepted cards are Visa and/or Mastercard credit or debit cards from a listed set of banks (AU Small Finance Bank, Axis, Bank of Baroda, Bank of India, Citi, HDFC, ICICI, IDBI, IDFC, IndusInd, Kotak, RBL, SBI, SBM, Standard Chartered, Yes Bank), with card types per bank on the page [M].
- If payments fail repeatedly for reasons other than insufficient funds, change the default payment method or add a new one [M]. If failed payments disable the account, pay the current balance with Pay now [M].

Foreign transaction fees. Questions about these go to the bank or default payment provider [M].

Other regional specifics: Brazil Boleto (see 2.2), Vietnam VNPay (2.2), tax rules (2.6). No page read gives dates for the India rules.

Sources: F21, F43, F44, F105–F108, F241, F242, F364–F366, F391, F392, F413

#### Tax registration numbers by country

Meta sells ads from different company entities in different countries, so the tax and paperwork rules that apply to a purchase depend on where the buyer is located and whether the buyer is a business. In many countries the rule works the same way: if you enter your tax registration number in the ad account settings, Meta treats the purchase as a business purchase and does not add the local sales tax; if you do not, Meta treats you as an ordinary consumer and adds it. [M] Meta's help pages state the following country rules (as of December 2026).

| Country or region | What the help page says | Where the number goes |
|---|---|---|
| Australia | GST-registered business buyers should give Meta their ABN (Australian Business Number) so GST (goods and services tax) is not added. [M] | Ad account settings |
| Canada (federal) | GST or HST applies only when neither a GST ID nor an HST ID is on the ad account. [M] | Ad account settings |
| Canada (Quebec) | QST is added to Quebec purchases only when no QST registration number is on the ad account. [M] | Ad account settings |
| New Zealand | For purchases sold by Meta Platforms Ireland LTD, Meta applies no GST. [M] | Not applicable |
| Singapore | GST is added only when no GST registration number is on the ad account. [M] | Ad account settings |
| New Caledonia | GCT applies only when no RIDET number is on the ad account. [M] | Ad account settings |
| Taiwan | From 1 March 2023 Meta collects the business ID (BAN) to tell domestic individuals from business buyers. Buyers purchasing for a business purpose or group must enter a correct BAN; buyers who give none are treated as domestic individuals buying for non-business purposes. [M] | Ad account settings |
| Nepal | Buyers who give no business declaration are treated as purchasing for a non-business purpose. Business buyers should give Meta a declaration and their PAN. [M] | Ad account settings |
| Laos | A taxpayer identification number is entered in the settings. [M] | Ad account settings |
| Bhutan | GST applies when no taxpayer identification number (TIN) is on the ad account, and also when the services were not acquired for an economic activity carried on through a fixed place in Bhutan. GST-registered business buyers should give their TIN so GST is not added. [M] | Ad account settings |

One restriction is not about tax: advertisers located in Russia are currently unable to create or run ads anywhere in the world. [M]

Common mistake: assuming the tax is added to every invoice automatically and cannot be changed. The tables above show that, in these countries, a missing registration number on the account is the usual reason tax is charged. [I]

Sources: F560–F576

### 2.8 Business verification and organisation confirmation

[**Business verification**](14-glossary.md#business-verification) confirms that a business is the legal entity it says it is. It is required to access certain advertising, developer, billing and spending features [M]. [**Organisation confirmation**](14-glossary.md#organisation-confirmation) is the confirmation step for issue or political ad disclaimers; it uses documents proving the organisation's legal name, address and EIN (US employer identification number) when automatic confirmation fails [M].

#### Business verification steps

1. Only a person with full control of the business portfolio can start it [M]. If Security Centre cannot be accessed, the user may lack full control [M].
2. Open Security Centre in Meta Business Suite [M].
3. Enter the legal business name, address, phone number and website [M]. Details must exactly match the legal entity [M]. The website must load and use HTTPS [M].
4. Confirm the connection by email, phone, text message, WhatsApp message or domain verification [M].
5. If details are not matched, official documents such as a business licence may be requested [M].
6. A decision may take up to 14 working days [M].
7. Editing business details requires completing verification again [M].

Advertisers who pay by monthly invoicing do not need to upload documents [M]. An "Ineligible for verification" message means verification in Security Centre is not needed, though another platform may still ask [M].

#### Organisation confirmation documents

If auto-confirmation fails you must submit documents proving legal name, address and EIN [M]. Up to two documents; both must contain the organisation's legal name [M], and must prove it is legally registered with official authorities [M]. Accepted: a business credit report from Equifax, Experian or TransUnion [M]; federal business tax returns stamped or approved by the IRS [M]; Schedules C, E or F from personal returns stamped or approved by the IRS [M]. Not accepted: utility bills [M]; tax returns you or your company filed yourselves, or self-filled forms without a government stamp [M]; a Social Security number in place of the EIN [M]. Documents without both the legal name and an EIN will not be approved [M]. Review is within 48 hours for disclaimer confirmation, while business verification can take up to 14 working days [M].

#### Rejection reasons

| Reason | Source |
|---|---|
| False or misleading information, or suspected | [M] |
| Verifying a portfolio you do not own or represent | [M] |
| Details not matching the legal entity | [M] |
| Circumventing review | [M] |
| Documents lacking legal name or EIN | [M] |

A rejected application may be eligible for appeal [M]. To check a rejected verification, visit the platform where it was started, such as Security Centre or Commerce Manager [M].

Sources: F114, F346–F350, F373–F390, F393–F397

#### What the two checks are
**[Business verification](14-glossary.md#business-verification)** is the process in which Meta checks that a business is a real, legally registered organisation. **[Organisation confirmation](14-glossary.md#organisation-confirmation)** is the confirmation of your link to that organisation, used here in the sequence of steps for advertisers who must prove who they are (for example, for disclaimers on political ads). [I] The help pages describe the same ordering of methods each time: an automatic attempt first, then documents.

#### The automatic route
1. Meta first tries to confirm the business automatically through a trusted partner. [M]
2. If the business is found, you are asked to confirm your link to it. [M]
3. The confirmation code is sent to the phone number or email address listed for the business. [M]
4. The email address used must be on a domain similar to the website returned. [M] Example: if the record shows the website shop-example.com, a code sent to someone at shop-example.com fits; one sent to a free webmail address does not. [I]
5. If no matching record is found, you can select "My business isn't listed" or "None of these match". [M] That sends you to the document route.

#### The document route (United States example)
Each document must show the legal name, the business address and the EIN (Employer Identification Number, the US tax ID for businesses). [M]

| Accepted | Rule |
|---|---|
| EIN assignment letter issued by the IRS | Accepted. [M] |
| IRS forms carrying IRS stamps, headers or letterhead | Accepted. [M] |
| SEC Form 10-K, 10-Q or 8-K filings | Accepted only if no older than one year. [M] |
| Self-filled forms | Not accepted: documents must be official documents issued by authorities. [M] |

Submitted documents are reviewed within 48 hours. [M]

#### Disclaimers
To create a new disclaimer and upload documents, use the "Issue, electoral or political ads" tab in your Page's Settings. [M] If a disclaimer is not approved, recheck the documentation rules above to make sure all required information is provided. [M]

#### Tax ID and business name route (other regions)
Entering a TIN (taxpayer identification number) and a business name triggers a request to upload the business registration document for validation. [M] Upload a copy of the document issued by the government authority. [M] If validation fails although the details are valid, the advertiser is probably identifying as a household or individual. [M]

Common mistakes: sending a document missing one of the three required items (name, address, EIN); sending a filing older than a year; using an email address on an unrelated domain. [I]

Sources: F601, F608–F622

### 2.9 Account quality, restrictions and disabled accounts

[**Account quality**](14-glossary.md#account-quality) is the area in Meta's tools that shows the health of your ad account and its assets, and any notices about problems. A [**disabled account**](14-glossary.md#disabled-account) is an ad account Meta has switched off so that it cannot run ads. [A] The module on policy and account quality (13) covers what disables accounts in depth; this section covers only what the billing pages say.

What the platform's own pages in this module say:
- Failed payments can lead to a disabled ad account. The current balance can then be paid with the Pay now button [M].
- Advertisers who disagree with billing or spending options can request a review through support in Business Support Home [M].
- Only budgets, spending limits and available funds pause ads; passing the payment threshold does not [M].
- Advertisers with several ad accounts must complete Vietnam validation for each account they own [M].

Because the pages read give no step-by-step appeal procedure, the appeal steps, review times and recovery rules in this area come from a Meta AI assistant and from practitioners. They are listed under Hypotheses and Evidence below, not as rules.

Common mistake: appealing before fixing the cause. A Meta AI answer says to fix the root cause first (edit or delete violating ads, make sure the payment method is valid, complete any requested verification) [A]; practitioners say to clear any unpaid balance first (see Evidence).

Sources: F59, F205, F404, F413, F414

#### Triggers, responsibility and support

**[Account quality](14-glossary.md#account-quality)** is Meta's overall view of how well an ad account follows its advertising rules and payment obligations. A **[disabled account](14-glossary.md#disabled-account)** is an ad account that Meta has switched off so it can no longer run ads. [I] The platform's pages read cover only a few triggers and responses; the rest is in the evidence section below.

#### Facts the help pages give
- The account owner remains responsible for all advertising expenses even when access is shared with others. [M] Giving an agency or colleague access therefore does not move the bill.
- A website that fails to load or is not HTTPS compliant (a secure web address starting with https) can lead to an ad being rejected. [M]
- Unpaid balances stop delivery. After payment is processed, delivery resumes; see 2.11. [M]

#### How to ask for human help
Support is requested by clicking Contact support at the bottom of the relevant help page. [M]

Sources: F590, F591, F603, F623

### 2.10 Turning ads on and off and delivery status

#### Turning ads on and off

1. In Meta Ads Manager click the toggle beside each campaign, ad set or ad you want to turn on or off [M].
2. Turning an ad off tells the delivery system to stop delivering it, which can take a few minutes [M].
3. Turning off a campaign also turns off every ad set and ad inside it [M].
4. To remove ads rather than turn them off, use the separate article on deleting ads [M]. If an ad is not running although it was not turned off, the page points to a separate troubleshooting article [M].

#### Statuses and billing

| Situation | What happens to delivery | What happens to billing |
|---|---|---|
| Payment threshold reached | Ads keep running [M] | Charge to the payment method [M] |
| Account or campaign spending limit reached | Ads pause; account stops spending [M] | No new spend |
| Daily spending limit reached | Ads pause until reset (12:00 or 00:00 in the account time zone as the page words it) [M] | Resumes next day |
| Prepaid funds run out | Ads pause [M] | No charge by threshold [M] |
| Line of credit used up | Ads pause [M] | Invoice later [M] |
| Failed payment | See 2.11 | |

Resetting the amount spent to USD 0 lets ads run again [M]. After a limit is raised or removed, ads restart in about 15 minutes [M]. Ads targeting Russia are currently paused [M].

#### Reading status by software

One effective_status webhook subscription covers status changes at campaign, ad set and ad levels [M]. It arrives under the shared field_changed field, with the affected field listed in changed_fields [M]. The payload does not carry the new status value, so your system must poll the object to read it [M].

Sources: F136, F140, F174, F205, F214, F230, F255, F410–F412, F434–F442

#### Levels, limits and what you pay

Ads are controlled at three levels, and each has its own switch. To find the item to switch, select the Campaigns, Ad sets or Ads tab at the top of the screen. [M]

A spending limit stops delivery in a particular way. When a campaign spending limit is reached, all ad sets and ads in the campaign stop running. [M] On reaching a limit you get a pause notification, but ads still show as active in Meta Ads Manager. [M] The mechanism: the toggle you set remains "on" because you did not switch anything off; the limit, not you, stopped delivery. So a status of "active" with no spending is a reason to check limits and payment before suspecting the ad itself. [I]

Budget versus bill: a USD 30 budget over one week, with USD 25 actually spent based on performance, gives a bill of USD 25. [M] The budget is a ceiling, not a charge.

A small number of ads have a minimum spend. Some types of advanced ads have a minimum spending requirement, and any such requirement is shown during ad creation. [M] Meta gives estimates of audience reach and potential results before you finalise ads, and sends notifications on performance during and after the campaign. [M] Note that a high opportunity score does not reflect actual or future performance. [M]

Where to buy: buying ads from your Facebook Page offers fewer customisation options than Ads Manager; Ads Manager gives a step-by-step creation guide with advanced options. [M] Ads Manager can be used on a computer and in the Ads Manager app. [M]

Payments for Meta ads cover ads on Facebook, Messenger, Instagram, WhatsApp and Meta Audience Network. [M]

Sources: F577, F578, F587, F593–F600, F602, F607

### 2.11 Payment declines and failures

A decline means the bank or provider refused a charge. The causes below mix official and practitioner statements; the tag in each row shows which.

| Cause | Check | Fix |
|---|---|---|
| Card not verified or not authorised for recurring charges | Verification status [M] | Complete verification [M] |
| India: bank does not support e-mandate | Bank support before adding the card [M] | Use a supported card [M] |
| Repeated failures other than insufficient funds | Payment activity [M] | Change the default method or add a new one [M] |
| Unpaid balance blocks adding a bank account | Unsettled charges [M] | Add a different method, then use Pay now [M] |
| Account disabled after failed payments | Balance [M] | Pay now [M] |
| Card used on too many ad accounts | Typically up to ten, country-dependent [P] | Use another card [P] |
| Expired card | Expiry date [P] | Update the card [P] |
| Card with a per-transaction limit | Card limit [P] | Lower the payment threshold to match [P] |
| Foreign or currency fees | Bank statement [M] | Ask the bank or provider [M] |
| No charge attempt reached the bank | Meta's message [P] | Wait, or remove and re-add the method [P] |

Sources: F23, F43, F101, F107, F121, F125, F128, F234, F364, F365, F366, F413, F66

#### What happens when payment fails
Ad delivery resumes once a payment has been processed. [M] If a payment is blocking your account, use the Pay now flow and enter the amount you want to pay. [M] After paying, new ads can be created and existing ads resume running. [M]

Timing depends on the method. Meta can take up to three business days to reconcile Boleto payments (a Brazilian cash-voucher method), so delivery may not resume the same day. [M]

#### Finding where to manage payments
Open Menu from your profile in the top right to manage ad payments. [M]

#### Matching a charge on your bank statement
1. Pick the date range for the transactions you want to view in the billing area. [M] A receipt can be downloaded with the download icon under Action. [M]
2. On the statement, match the time frame to the Meta Ads transaction. [M]
3. Search for the reference number, which starts with FACEBK* or FACEBOOK INC. followed by the 10-character number. [M]
4. A statement may show only an incomplete reference number; if so, contact the bank for the full number. [M]

#### Small charges that look strange
A recent small card charge from Meta is likely a temporary authorisation used to validate the card, and it is voided immediately. [M] A voided charge should disappear from the statement within 3 to 5 working days. [M] In India the verification charge is INR 3, and ad delivery is not affected unless the payments fail. [M] The mechanism: the issuing bank holds the amount briefly and then releases it, so the money was never collected. [I]

Sources: F579–F586, F588–F592, F604–F606

### 2.12 Business tools tied to messaging accounts

Only the parts that touch accounts, access or billing are covered; messaging behaviour belongs to modules 08 and 26.

#### Meta Business Agent billing

- A credit line used for Meta Business Agent must be owned by your business or shared within the same ultimate organization [M]. It supports the agent only if Meta Business Agent is listed as a supported product; ads-only or WhatsApp-only lines do not qualify [M].
- A credit or debit card is the alternative if no eligible credit line exists [M]; Visa and Mastercard are supported [M]. An account already on a credit line cannot be switched to card payments [M].
- For a shared credit line, the source Business Manager must accept the Meta Business Agent terms and set up monthly billing first [M].
- Billing location and currency cannot be changed once set [M].
- Messaging account billing is separate; adding a payment method there does not fund agent billing [M]. Creating the Messaging account attaches no payment method [M]. A zero balance does not prove payment setup [M].
- The account needs permission to manage the business's WhatsApp assets and billing [M]. The business that owns the phone number must accept the agent terms in WhatsApp Manager [M]. Setup is available only for eligible phone numbers [M].
- Completing account, terms and payment setup does not turn the agent on [M]. Before a payment method is attached it can be enabled for allow-listed consumers only; widening to everyone requires a payment method [M].

Sources: F2–F7, F75–F82, F245, F246, F470–F472

#### WhatsApp Business Tools MCP access

The server is in beta, so its interface may change [M]. You need admin access (the MANAGE role) to each business and to the WhatsApp-enabled app [M]. The WhatsApp Business Cloud API terms must be accepted or messaging and phone registration stay blocked [M]. A payment method set up through the payment tool is needed to send billable messages [M]. Permissions can be reviewed and revoked under Settings, Your Activity, Business Integrations [M]. The system-user tool returns a link to System Users in Business Settings where you generate the token yourself [M].

#### Seller tooling access

The Commerce API is invite-only beta; access is through a Facebook representative [M]. Until App Review approval an app can only access test commerce accounts [M]; App Review needs a video walkthrough [M]. Managing orders in both Commerce Manager and the API can cause inconsistency, so limit permissions to trained staff [M].

Sources: F74, F130, F452–F454, F456–F460, F463, F467

#### Setup, sending and message limits

Two Meta tools connect ad and business accounts to messaging (as of December 2026). Both belong to developer and integrator workflows more than to billing, but they depend on the same business accounts and permissions.

#### WhatsApp Business tools server (MCP)
An MCP server (Model Context Protocol, a standard way for AI assistants to call outside tools) lets a supported assistant act on a WhatsApp business account.
- Supported clients: Claude Code, Claude Desktop, ChatGPT, Codex CLI and the Codex app, on a current version. [M]
- Connecting requires completing OAuth authorization; no client ID is needed (automatic registration) and you do not need to create or configure a Meta app. [M]
- The server is rolling out gradually, so it may be unavailable to your account even after your client connects. [M]
- The business_management scope lets the server discover and act on the businesses you administer and selected during consent. [M] A working connection is one where a read-only call returns your businesses instead of an authentication or permission error. [M]
- A missing prerequisite returns an error saying what to fix and linking to the fixing page. [M] Requests are rate limited per user and per tool. [M]
- A free-form text message is delivered only inside the 24-hour customer service window; otherwise an approved template is needed. [M] The send tool asks you to confirm the target first. [M] A separate tool subscribes a WhatsApp account to your app's webhooks so events are delivered. [M]

#### Meta Business Agent
Setup requires accepting the Meta Business Agent Terms of Service. [M] If the phone number stays Pending, it may need registering through the Cloud API after verifying ownership. [M] After setup the agent shows "Agent is off": set up but not replying. [M] To launch to all WhatsApp users, set ai_audience to EVERYONE and rollout.enabled to true, then read the settings back. [M] These settings do not override conversation routing or another app's control of a thread. [M] Enabling the agent can make it reply to new customer conversations, so enable it only when ready. [M] Integrating for another business requires that business to accept the terms and the integrator to complete Tech Provider onboarding. [M]

#### Interactive message limits
| Message type | Limits |
|---|---|
| cta_url | Body 1 to 1024 characters; button label 1 to 20; HTTPS button URL required; optional footer 1 to 60. [M] |
| Image | Public image URL or image ID, not both. [M] |
| Video | HTTPS MP4 or 3GPP, H.264 video and AAC audio, up to 16 MB; uploaded video IDs expire 30 days after upload; caption 1 to 1024. [M] |
| Document | Public HTTPS URL; caption 1 to 1024. [M] |
| interactive_list | 1 to 10 rows; body 1 to 4096; button text 1 to 20; row id 1 to 188; row title 1 to 24; row description 1 to 72. [M] |
| Reply buttons | Up to three; body 1 to 1024; titles 1 to 20 and unique. [M] |
| Location | Latitude -90 to 90, longitude -180 to 180, from a verified source. [M] |
| Carousels | 2 to 10 cards; card text 1 to 160; image URL only; url button text 1 to 20; multi quick-reply cards have 1 to 2 buttons, the same number on every card. [M] |
| multi_product | Needs a connected catalog; header 1 to 60; 1 to 30 product IDs. [M] |
| Flow | flow_id required (only for this type); label up to 20 characters. [M] |

Sources: F504–F516, F517–F523, F524–F559

## 3. Practitioner evidence

#### 2.1 Thresholds and billing dates
Practitioner articles agree with Meta's pages that thresholds start small and rise, and add rules of thumb on card limits and alerts.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Practitioner article, adadvisor.ai, 20 November 2026 | Threshold starts small, may rise as you pay and can be hit several times a month; reaching it triggers a charge without stopping ads; lower the threshold to match a per-transaction card limit | Automatic billing only | Agrees with Meta's pages; card-limit advice is the author's reading |
| Agency blog, agrowth.io | Threshold rises as successful payments are made; set billing alerts at about 80% of the threshold; a high daily budget against a low threshold on a new account can cause repeated failed micro-charges and holds | Opinion, no test data | Rise agrees; alert level and failure claim are not in Meta's pages |
| Practitioner article, auditsocials.com, 8 March 2026 | A new account may start with a USD 500 threshold before a successful payment | Opinion, global | No Meta page gives a starting amount |

Sources: F66–F71, F221

#### 2.2 Payment methods
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| adadvisor.ai, 20 November 2026 | After Pay now, the payment may take up to five minutes to show and existing ads resume unless something else stops them | Quotes Meta's page | Agrees with Meta |
| Practitioner article (dev.to), notices from 26 February 2026 | Card payments no longer accepted for high-spend accounts | Threshold not disclosed; region not given | Not found on Meta's pages read |
| Practitioner article (dev.to) | From 1 April 2026 qualifying high-spend accounts must move to monthly invoicing or direct debit; set up direct debit as backup | High-spend accounts | Not confirmed by Meta pages read |
| adadvisor.ai | Removal of a payment method needs no outstanding balance and active ads paused up to 48 hours first | Quotes Meta's Help Centre | Disagrees with the Instagram page, which says methods can be removed at any time; unresolved |

Sources: F109, F119, F126, F127, F276, F277, F443

#### 2.3 Spending limits and recovery
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| adadvisor.ai, 20 November 2026 | At the account spending limit, ads can stop delivering while still showing Active | No sample | Agrees with the Meta AI answer; not on a Meta page read |
| auditsocials.com, 8 March 2026 | Raise budgets temporarily before resuming paused ad sets; use a separate Business Manager per client; after recovery start at USD 50–100 per day and scale after 30 days; scale from USD 1,000 to USD 10,000 per day over weeks | Opinion | Not on Meta pages read |

Sources: F218–F220, F222, F223

#### 2.5 Invoicing
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| dev.to article (Matt Kundo, March, no year shown) | Monthly invoicing is a credit line with Net 30 terms; approval depends on account history and takes several business days; ads can pause mid-month if the credit line is below monthly spend; apply via Payment Settings | High-spend accounts | Net 30 and pause behaviour agree with Meta; application route not confirmed |

Sources: F278–F281

#### 2.8 Verification
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| auditsocials.com, 8 March 2026 | 30-day wait after failure; review in 2–5 business days; name mismatch is a common failure cause; scan originals, not screenshots; verify above USD 1,000 per month | Opinion, no sample | Review time disagrees with Meta's up to 14 working days; name mismatch agrees; others not on Meta pages |

Sources: F377, F405–F409

#### 2.9 Disabled accounts and appeals
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| auditsocials.com, 8 March 2026 | Restricted accounts may have daily budget forced to USD 50–250; unresolved for 7 days usually means disabled; failed payment retried up to 3 times over 72 hours then restricted; clear any balance before appeal; appeal within first day; wait 48 hours before a second appeal; first response 3–7 business days; new Business Manager flagged within 48 hours; 90-day probation; keep appeals under 500 words; check Account Quality each Monday; live chat for spend above USD 1,000 | Opinion, no samples | Not on Meta pages read |
| agrowth.io | Payment-related appeals can finish in 24–48 hours, plan for 3–5 business days; repeated failed charges over 24–72 hours put the method on hold | Opinion | Not on Meta pages read |
| adadvisor.ai | If a balance is unpaid, pay before appealing | Opinion | Partly agrees with Pay now guidance |

Sources: F123, F124, F422–F433, F475

#### 2.10 Pausing
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| agrowth.io | Ads are paused right after the first failed payment | FAQ, no data | Meta's pages read give no timing |
| dev.to article | Accounts that have not switched by 1 April will be paused; direct debit usually activates faster than invoicing | High-spend accounts | Not confirmed |
| auditsocials.com | Paused learning ad sets take several days to over a week to return to prior cost per result | No sample | Not on Meta pages |
| adadvisor.ai | Daily limit resets at 12:00 or 00:00 | Quotes Meta | Agrees |

Sources: F444–F448

#### 2.11 Declines and failures
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| adadvisor.ai | Payment method may be unsupported if used on too many ad accounts (about ten); deactivating an account with an unpaid balance does not cancel the debt | Country-dependent | Quotes Meta |
| nealschaffer.com, 6 September 2026 | One client's whole account stopped delivering when an expired card went unnoticed | Single anecdote | Consistent with failed-payment rules |
| agrowth.io | If no charge attempt reached the bank, wait or re-add the method | No test data | Not on Meta pages |
| auditsocials.com | Keep at least two payment methods; auto-reinstatement 1–24 hours after the balance clears; if 80% or more of revenue depends on Meta ads there is a single point of failure | Opinion | Not on Meta pages |

Sources: F120–F122, F125, F128, F129, F449, F450

#### Regional payment rules and costs
Practitioner material here is a single developer-blog calculation about card rewards. It is arithmetic, not measured data.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Developer blog author (date not given) | At a 2% to 3% card cash-back rate, a $10,000 monthly ad budget loses about $200 to $300 per month in rewards. | Assumes 2% to 3% cash back; opinion | No platform page found says this; the arithmetic is correct (2% of 10,000 = 200; 3% = 300). [I] |

Sources: F626

#### Account quality, restrictions and recovery
The sources below are agency or blog opinions without sample sizes. Treat the timings as claims, not rules.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Blog author (March 2026) | A payment-related restriction usually lifts within 24 hours after successful payment. | Opinion; no sample | The platform says delivery resumes once payment is processed, with no hour figure. |
| Same author | Recovery after a chargeback against Meta typically takes 7 to 14 days after the chargeback is resolved; reversing it takes 2 to 4 weeks of documentation. | Opinion | No platform page found gives these times. |
| Same author | Unpaid balances go to collections after 60 days. | Opinion | Not on the platform's pages used here. |
| Same author | Ad sets that had exited learning before a pause still take an efficiency penalty in the first 72 hours after resuming; check at day 7 and duplicate if cost per result is above baseline. | Opinion; no sample | No platform page found confirms it. |
| Same author | An assigned Meta representative is available at $10,000 or more per month; a landing page can be re-crawled with the Facebook Sharing Debugger; managed agency partnerships cost 10 to 20% of ad spend. | Opinion; threshold unsourced | Not confirmed by the platform. |
| Trade press (July 2026) | Meta's July 22, 2026 health and wellness policy rewrite extends 18+ targeting to weight-gain products, drops side-by-side before/after bans and adds bans on disease-cure and clickbait claims. | Summary of platform policy | Policy summary; check the platform's policy page. |
| Trade press (no date) | For US-targeted ads, investment promotions are allowed only from accredited brokerages or licensed advisors verified by Meta, including educational content. | Summary | Check the platform's policy page. |

Sources: F632–F642

#### Turning ads on and off, delivery
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Marketing blogger (September 2026) | Set each ad set's daily budget to at least 5 times the target cost per optimisation event. | Opinion; no test data | The platform says daily budget should generally be at least ten times the average cost of the performance goal (USD 5 link click: USD 50 a day); with cost-per-result goal bidding, at least five times (USD 5 goal: USD 25). The author's 5x matches only the second case. |
| Same author | One client's pixel fired several times on one page, creating duplicate events that confused optimisation. | One anecdote | Not stated by the platform. |
| Same author | Keep text under 20% of an ad image's area; account-level delivery issues typically resolve in 1 to 24 hours; most ads begin serving within 24 hours of submission. | Opinion | No source given for the thresholds. |

Sources: F627–F631

## 4. Field hypotheses (untested)

#### Meta AI assistant answers (to test, not rely on)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI answer, undated | You are charged on the monthly bill date even if the threshold is not reached; threshold may rise as you spend and pay; you can set a lower threshold in Billing > Payment settings; a 2,000,000 VND threshold charges the card at 2,000,000 VND | Check the next charge date and amount in Payment activity | Pages agree on date and rise; lower-threshold route not found |
| Meta AI answer | Thresholds and billing dates work the same for VND; amounts shown in VND | Compare an VND account's receipts | Not on a page |
| Meta AI answer | Account spending limit is lifetime, takes about 15 minutes, admin-only, boosts show Active but stop delivering; history under Billing > Transactions > Account spending limit | Set and check in a test account | Mostly agrees |
| Meta AI answer | Prepaid accounts are not charged by threshold | Open a prepaid account | Agrees (see 2.3) |
| Meta AI answer | Business Manager ad account limit depends on history; new businesses start at 1–5 ad accounts; increase via Business Settings > Business Info | Check the limit in Business Settings | Not on a page |
| Meta AI answer | Hitting an active-ads limit: pause or delete old ads | Test | Not on a page |
| Meta AI answer | Edits to targeting, creative, optimization or billing event trigger a new ad review | Edit an approved ad and watch status | Not on a page |
| Meta AI answer | Unusual activity, ownership issues and policy violations cause restrictions; notices in Account Quality; appeal via Request Review; usual review 24–48 hours; re-appeal only after fixing the issue | Observe a real case | Not on a page read |
| Meta AI answer | Business verification is needed for political ads, WhatsApp Business API and higher messaging limits; most small boosts do not need it; start in Security Center | Open Business Settings | Partly agrees |
| Meta AI answer | Currency conversion matters only if the payment method is in another currency | Compare statement | Agrees |

Sources: F60–F65, F117, F118, F207–F217, F244, F275, F398–F404, F415–F421

#### Account quality
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer (Meta AI) | Many people hiding or reporting your ads is a common cause of restrictions. | Compare restriction dates with spikes in negative feedback in the ads feedback data. | Partly supported by platform material on restrictions; the frequency is not published. |
| AI assistant answer (Meta AI) | Typically up to 250 ads per Page can be active at once; more can exist as draft or inactive. | Try activating ads beyond the count and note when delivery is blocked. | The same answer says there is no fixed public hard cap; no platform page found gives 250. |

Sources: F624, F625

## 5. What is not known

- Meta does not publish the starting payment threshold amount, the rise per payment, or the grace period length.
- Meta's pages disagree on whether VAT counts toward the threshold (one Vietnam summary says it does; the VAT pages say it does not make the threshold come sooner).
- A practitioner's removal rule for payment methods conflicts with the Instagram "Manage ad payment options" page; unresolved.
- How "cannot set a limit below amount spent" and "estimate counts only spend since creation" fit together is not explained.
- The daily spending limit reset time is stated as "12:00 or 00:00".
- Whether Vietnam prepaid VAT is inclusive or exclusive of the funded amount.
- The spend threshold for the 2026 card-payment change, the region, and whether the 1 April 2026 date is a Meta rule.
- The invoicing application route.
- Appeal timelines, payment retry counts, 30-day verification wait, probation length: not found on Meta pages.
- No platform page found gives how long a payment-related restriction lasts after paying, or how long chargeback recovery takes.
- The platform does not publish a number of ads allowed per Page, an assigned-representative spend threshold, or a collections timeline.
- The help pages used here describe the US document list for organisation confirmation; lists for other countries are not covered.
- It is not stated which limit (account or campaign) the "ads still show as active" pause notice refers to beyond the page's wording.
- The Commerce Platform (Shops checkout) guides were set to be deprecated on 4 September 2025 when Shops checkout on Facebook and Instagram was to end; they are not billing material and are left out.

## 6. Check yourself

1. Your payment threshold is reached on a Tuesday afternoon. Do your ads stop, and what happens instead?
   **Answer:** No. Ads keep running, and Meta charges the payment method for the outstanding amount. Only budgets, spending limits and available funds can pause ads; passing the threshold does not.

2. A colleague says the payment threshold is the most the account can spend. What is wrong with that?
   **Answer:** The threshold only decides when you are charged. Budgets and spending limits cap how much is spent. Meta sets the threshold, and you can only add an optional maximum to cap automatic payments.

3. You want to add a spending limit to an account that pays from available funds. Can you, and what is the rule about prepaid accounts and thresholds?
   **Answer:** No. An account that pays from available funds cannot set an account spending limit, and it also has no payment threshold. Ads on such an account pause when the funds run out.

4. Ads show as active in Ads Manager but have stopped spending. Which things should you check first, and why can the status mislead?
   **Answer:** Check whether a campaign or account spending limit was reached, and check payment. When a limit is reached you get a pause notification, but the ads still show as active, because you did not switch anything off; the limit stopped delivery.

5. You set an account spending limit and later want to restart paused ads. What are the options?
   **Answer:** Change the limit, remove it, or reset the amount spent to USD 0. Only an admin can reset it, and ads restart in about 15 minutes after the change. The amount spent does not reset by itself each month unless the account has the optional monthly reset.

6. Ads Manager shows USD 1,350 spent this month, but the bank shows USD 1,000 charged. Give a reason this can be normal.
   **Answer:** With a USD 500 threshold, two charges have been made and USD 350 is owed but not yet charged. Ads Manager only gives an estimate, and results can take up to 48 hours to process. Bank statements may also include provider fees or currency differences.

7. A business in a country where VAT is added only when no tax number is on the account keeps being charged VAT. What is the likely cause and fix?
   **Answer:** The tax registration number is probably missing from the ad account. In many countries, giving a valid tax ID or confirming business use is what stops VAT being added, so the number must be added in the account settings.

8. Why might an advertiser fail to get organisation confirmation by documents in the United States?
   **Answer:** Each document must show the legal name, address and EIN. Self-filled forms, utility bills, a Social Security number instead of an EIN, and filings that are too old are not accepted.

9. A payment failed and the ad account was disabled. What does Meta's help material say to do first, and what is not established?
   **Answer:** Pay the current balance with the Pay now button, then delivery resumes once payment is processed. Meta's pages do not give a step-by-step appeal procedure or recovery times; those come from practitioners and an AI assistant, and should be tested, not relied on.

10. A small card charge from Meta appears and then vanishes from your statement. Is something wrong?
    **Answer:** Probably not. It is likely a temporary authorisation to validate the card and is voided at once. A voided charge should disappear within 3 to 5 working days, and in India the verification charge is INR 3.

## 7. Connects to

- [04 — Bidding and budget](04-bidding-budget.md): budgets set what you want to spend; the limits and funding here decide what can actually be spent and charged.
- [08 — Leads and messaging](08-leads-messaging.md): messaging accounts and their business tools depend on the same business accounts, permissions and payment setup.
- [11 — Diagnostics](11-diagnostics.md): when ads stop delivering, check limits, funds and payment before suspecting the ad itself.
- [13 — Policy and privacy](13-policy-privacy.md): policy problems are the main route to restrictions and disabled accounts; this module covers the billing side only.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): spend numbers differ between reports, receipts and statements, so reading them correctly matters.
- [26 — AI tools and automation](26-ai-tools-automation.md): agents and automated tools need the same account access, permissions and payment setup.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-16 | Sub-sections 2.7 to 2.12 each appeared twice, with different text. Each pair is now one sub-section: the first copy, then the second. No statement, table or Sources line was added, removed or reworded; four sub-headings were added to mark where the second copy starts | 2.7–2.12 |
