# 25 — Admin and billing

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (13 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-16 (June 2026 pacing change confirmed and added to section 2; see section 8)

**Where this sits:** This is the money-and-accounts module. Earlier modules explain how ads are bought and delivered; this one explains who pays for them, how the bill reaches you, and what can switch an account off. It also covers the agency side (manager accounts and the Partners badge).
**Read first:** [00 — Foundations](00-foundations.md), [01 — System model](01-system-model.md), [13 — Policy and privacy](13-policy-privacy.md)
**After this you can:**
- Set up billing and choose between automatic payments, manual payments and monthly invoicing.
- Read an invoice, a statement and the tax on them, and pay an invoice so it is matched correctly.
- Explain why a payment was declined or an account suspended, and take the right next step.
- Set and read account budgets and account limits, and tell them apart from campaign budgets.
- Describe what the Google Partners program is for and how an account is cancelled.

## 1. The idea in plain words

Before Google shows a single ad for you, it wants to know who is responsible for the bill. So the first thing that happens is a record is made: a name, an address, tax details and a way to pay. That record is shared with other Google products, and your advertising account is then attached to it. If an agency runs your account, a manager account sits in the middle and holds the link.

Next comes the question of when you pay. You can pay after the ads have run and let Google charge a card on its own. You can pay first, adding money yourself and watching it get used up. Or, if you are large enough and Google approves you, you can get one invoice a month and pay it by transfer. Which of these you are offered depends on your country, your currency and your business, so the same advertiser can see very different options from a colleague abroad.

Then the paperwork arrives. Invoices, statements and tax documents each do a different job, and the tax on them depends on where your billing address is and what you told Google about your business. When you pay by transfer, a small detail such as which invoice number you quote decides whether your money lands on the right bill.

Things go wrong in a few predictable ways. A card is declined and ads stop. A bank is asked to reverse a charge, or someone breaks a policy, and the account is suspended. Someone who should not have access gets in, and Google freezes spending to protect you. Knowing which of these you are in tells you what you can still do and what to try first.

Finally there are the controls that keep spending sane: a cap across the whole account for invoiced advertisers, limits on how many accounts and objects you can hold, and a temporary limit Google may impose when activity looks odd. For agencies there is also a public badge, and for everyone there is a way to close an account for good.

A beginner should care because billing mistakes are the most avoidable reason for ads to stop. A wrong account type, a missing invoice number or an unpaid balance can switch off campaigns that were performing well.

### Key terms used in this module

- [**payments profile**](14-glossary.md#payments-profile): the record of who pays. It holds the name, address, account type, tax status, payment methods and the people allowed to manage it, and it is legally responsible for the costs of the accounts attached to it; it is shared across Google products. [M]
- [**billing setup**](14-glossary.md#billing-setup): the link between one or more Google Ads accounts and a payments profile, which also records how the bill is delivered. [M]
- [**manager account**](14-glossary.md#manager-account): an account (often called an MCC) that manages other accounts; the paying manager is the one holding the billing setup for a client account. [M]
- [**link-management permission**](14-glossary.md#link-management-permission): the right to decide which manager accounts may use a given payments profile. [M]
- [**Sequential Liability**](14-glossary.md#sequential-liability): an agency arrangement with two payments profiles, where the account is billed to the agency's profile and the advertiser's profile is liable if the agency does not pay. [M]
- [**postpay**](14-glossary.md#postpay): ads run first and Google charges your payment method afterwards; shown in the interface as automatic payments. [M]
- [**automatic payments**](14-glossary.md#automatic-payments): charges Google collects without any action from you. [M]
- [**prepay**](14-glossary.md#prepay): you put money in first and ads draw it down; when it is used up, ads stop. [M]
- [**manual payments**](14-glossary.md#manual-payments): payments you start yourself, which is how prepay is shown in the interface. [M]
- [**monthly invoicing**](14-glossary.md#monthly-invoicing): Google bills a credit line each month and you pay the invoice within agreed terms, by transfer or check rather than card; only approved businesses qualify. [M][I]
- [**invoice**](14-glossary.md#invoice): a bill listing what you owe for a period and when it is due. [M]
- [**statement**](14-glossary.md#statement): a summary of billing activity for a period; it records what happened but does not itself ask for payment. [M]
- [**local tax invoice**](14-glossary.md#local-tax-invoice): in many countries, a bill in the format the local tax authority requires, so the advertiser can do local accounting and tax reporting. [I]
- [**credit memo**](14-glossary.md#credit-memo): a document that reduces the balance due on an invoice. [M]
- [**FIFO**](14-glossary.md#fifo): first in, first out; incoming payments are applied to the oldest open invoices first unless you say otherwise. [M]
- [**consolidated billing**](14-glossary.md#consolidated-billing): a manager account combines all linked account invoices from one month into a single invoice, so one payment covers all of them. [M]
- [**billing country**](14-glossary.md#billing-country): the country of the business address on the payments profile; it decides which billing options and which currency are available. [M]
- [**account budget**](14-glossary.md#account-budget): a spending cap on the whole account, across all campaigns, for a date range you choose; it exists only for monthly invoicing. [M]
- [**suspension**](14-glossary.md#suspension): Google's action to stop an account from advertising anywhere; different from a pause, and the account stays viewable. [M]
- [**Google Partner**](14-glossary.md#google-partner): a recognition scheme (badge and public company profile) for agencies and third parties that manage Google Ads accounts for customers. [M]

## 2. Mechanics

### 2.1 Billing setup and payments profile

Before any ad can run, Google needs to know who is legally responsible for the cost, how that party will pay, and which Google Ads accounts the costs belong to. Google Ads splits those three questions across three objects: a payments profile (who pays), a billing setup (the link between a Google Ads account and a payments profile, plus how the bill is delivered), and, in agency structures, a paying manager account (the account that owns the billing setup). This section explains each object, how they connect, who may change them, and what happens when a link breaks.

#### The payments profile

A [**payments profile**](14-glossary.md#payments-profile) is the record that holds the legal and financial identity behind an advertising account: business or personal name, address, account type, tax status, payment methods and the list of people allowed to manage it. More precisely, it is the Google-wide payments record that Google Ads uses to charge costs, and it is the profile legally responsible for the costs of the accounts attached to it [M][I]. It is shared across Google products, not owned by Google Ads alone: editing the users or details of a profile from inside Google Ads also changes them for any other Google product that uses the same profile [M].

Each profile has a unique **payments profile ID**, a 12-digit number written in the format 1234-5678-9012 [M]. You find it in three places: in Google Ads under the Payments profile section of Settings in the Billing menu; on the first page of a monthly invoice in the field called Billing ID or Payments Profile ID; and, on the cover page of each invoice [M]. You need this number whenever you ask Google for billing help, request a link between a manager account and a profile, or submit proof of payment [M].

Do not confuse it with two similar numbers. The **Payments account ID** used in the bulk-upload template is 16 digits and is a different number from the 12-digit profile ID [M]. The **customer ID** identifies the Google Ads account itself, not the payer: after you sign in and click your profile picture, it is listed under the account name [M]. Each Google product account has its own payments account, so a business with three product accounts has three payments accounts under one profile, and each Google Ads account is linked to its own unique payments account [M].

How the profile is created depends on the payment setting (the arrangement that decides when and how you pay; Section 2.2 covers the settings). On the self-serve settings, [**postpay**](14-glossary.md#postpay) (Google charges after the ads have run) and [**prepay**](14-glossary.md#prepay) (you add money first and ads draw it down), a payments profile is created automatically when you create a new Google Ads account [M]. During that setup you must indicate the correct account type, Individual or Organization [M]. Account type matters because an Individual-type profile can have only one Admin at a time, and an Individual-registered account cannot add or remove users or change payments profile permissions [M]. Section 2.6 covers tax status, which is chosen in the same setup.

In Brazil, the profile cannot be created until identity is verified: Individual accounts confirm the CPF (the Brazilian personal taxpayer number) and date of birth, and Organization accounts verify the CNPJ (the Brazilian company taxpayer number) [M]. A CPF must be valid and in regular status with the Brazilian tax authority (Receita Federal) to be verified [M].

Common mistakes: copying the customer ID where the profile ID is needed, and copying the 16-digit Payments account ID where the 12-digit profile ID is needed. Check the digit count first.

Sources: F69, F80, F84, F113, F235, F236, F237, F238, F239, F240, F241, F247, F83, F174, F63, F64

#### Where billing settings live and who may use them

In the web interface, billing settings are on the Billing tab in the left-side navigation menu [M]. In the Google Ads mobile app, tax status, address and billing contacts are updated under Payment settings in Billing [M]. The billing summary is Billing, then Summary [M]. Account adjustments (credits or debits Google applies to your balance) appear on the Billing Summary or Transactions page, not on the Campaign tab [M]. An outstanding balance appears as Current balance in the billing summary [M]. Within Settings, the Payer details section is where you edit payments profile information and where country-specific tax fields sit [M].

Access to billing has two separate layers, and mixing them up is the most common reason a person "can see billing but cannot change it":

| Layer | What it controls | Where you check it |
|---|---|---|
| Google Ads account access | What you can do in the Google Ads account, such as Admin or Billing access | The account's access settings |
| Payments profile access | What you can do on the payments profile, such as Admin, Edit payments, Manage users, or read-only | Settings in the Billing menu, Payments users section |

The two are set separately [M]. To check your own profile access, open Settings in the Billing menu and look at the Payments users section; to check another user's, select that user there [M].

What each level allows, as the help pages describe it:

| Action | Who can do it |
|---|---|
| Change the payment setting | Payments profile Admin or Edit Payments, or Google Ads account Admin or Billing [M] |
| Add or remove payments users | Admin or Manage users permission on the profile [M] |
| Delete payments users | Only a payments profile Admin [M] |
| Change payments-profile permissions (Payments users) | Only users with Admin or Billing access [M] |
| Edit payments profile details | Depends on access level, billing country and payment setting. Individual account types need Admin access on the profile; Organization account types need Admin on the profile or on the Google Ads account [M] |
| Dispute or request a change to an invoice | Only a payments profile Admin [M] |
| Request address or phone edits on monthly invoicing | Must be a payments profile user [M] |
| Opt out of electronic document delivery | Payments profile Admin or Edit users, or Google Ads account Admin or Billing users [M] |

Profile permissions themselves are changed in the Google Payments Center under Settings [M]. If you lack permission to edit the profile, contact the Primary Billing Contact or an Admin of the paying manager account [M]. A person who loses access to a Google Ads account also loses the ability to invite or remove users, update payment settings or edit payment-related information [M]. Country and account type are not editable at all in place: they change only through a billing transfer, and the country of a profile cannot be changed directly, so a new profile for the new country must be created [M]. Section 2.10 covers transfers.

If a payment method cannot be added or updated, or permission errors appear, the help pages suggest clearing the cache and cookies, opening an incognito window, or trying a different browser [M]. If the problem is an account owner name mismatch, fixing it needs Admin or Edit Payments access to the profile [M].

Sources: F36, F78, F82, F85, F86, F87, F88, F89, F90, F91, F13, F48, F66, F67, F81, F84, F114, F115, F151, F153, F189, F222, F231, F256, F257, F258, F284, F111, F112, F307, F220, F219

#### The billing setup

A [**billing setup**](14-glossary.md#billing-setup) is the object that ties one or more Google Ads accounts to a payments profile and records how the bill is delivered. In practice it is what you create when you press "set up billing" in an account [I]. Three facts define how it behaves:

1. A Google Ads account can have only one active billing setup at a time, so it has only one paying manager at a time [M].
2. One billing setup can serve several client accounts and produce one consolidated invoice per month [M]. Adding an account to a billing setup already used by another account puts both accounts on one consolidated invoice [M].
3. If you want a separate invoice for each account, create a new billing setup for each one [M].

Worked example [I]: an agency manages three clients, A, B and C. If A and B are attached to billing setup 1 and C to billing setup 2, the agency receives two monthly invoices: one covering A and B together, one covering C.

When you create a billing setup under a manager account, the setup asks under How you pay for an invoice name, an invoice delivery email, an optional mailing address, the bill-to address and a service agreement [M]. To start one for a new account from a manager account, choose "Create a new setup with a different payment method"; the new payments profile then needs your business name, address and payment instrument details [M]. If you select Create budget service agreement, the Payments contact must accept the agreements before billing setup is complete [M]. To use an existing monthly-invoicing credit line for a new account, the manager account must first be linked to a payments profile [M].

If you change a client account's billing setup, the picker lists only active setups with the same payments profile and currency as the current one [M]. After you enter a promotional offer (Section 2.9), changing the billing setup invalidates that offer [M].

Who may create or manage a billing setup: Admin, Standard or Billing-only access to the paying manager account, and the paying manager must be linked to the payments profile [M]. With a user-managed link, admin, standard and billing-only users of the linked manager account, or of a manager above it, can set up billing [M]. Billing setups created while a manager link existed stay visible after the link is removed [M]. A billing setup can be hidden, which removes it from the Billing setups page and from new account setup and account transfer; the Visibility filter on that page shows hidden ones again [M].

Sources: F15, F16, F24, F76, F77, F92, F94, F95, F109, F188, F234, F275, F276, F277, F278, F279, F280, F281, F282, F288, F94

#### The paying manager and the manager-account link

A [**manager account**](14-glossary.md#manager-account) (often called an MCC, "My Client Center") is a Google Ads account that manages other accounts, called child or client accounts. In billing, the **paying manager** is the manager account that holds the billing setup for a client account [I]. Its name and ID appear at the top of Billing settings and on the Billing tab of the Google Ads account [M]. To manage a child account from a manager account, the manager must be listed as Owner in the child's Admin, then Access and Security settings [M]. Consolidated billing requires a manager account [M]. To find the paying manager of a client, open the client account's Billing settings page and sign in through that manager [M].

A manager account is connected to a payments profile through a link. This link controls which payments profiles the manager's accounts may use.

#### Link-management permission

[**Link-management permission**](14-glossary.md#link-management-permission) is the right to decide which manager accounts may use a given payments profile. Rules:

- Each payments profile has only one manager account holding link-management permission, but one manager account can hold it for several profiles [M].
- Admin users of that manager account can view, approve or reject, link and unlink manager accounts on the profile, including linked manager accounts inside or outside the hierarchy [M]. To approve, reject or unlink you need the permission on the profile [M]. It shows as Yes in the Link-management permission column of the payments profile table [M]. Seeing which manager accounts are linked to a profile also requires it [M].
- Google recommends choosing the topmost manager account linked to the profile for this permission [M].
- Automatic assignment requires that the manager account is initially linked to the profile and that the profile has no fraudulent history [M].
- To change which manager account holds the permission, contact Google [M]. Profiles without link-management permission, or on Loi Sapin (a French advertising-purchasing law that has its own billing structure), can be linked only by contacting Google [M].
- To resolve an unassigned-profile error, opt your manager account in to link-management permission to claim ownership of the profile [M].

To see the list of payments profiles linked to a manager account you need at least read-only access to the paying manager or a manager above it [M].

Sources: F18, F19, F20, F33, F49, F74, F75, F230, F186, F289, F290, F39, F270, F296, F297, F298, F299, F300, F301, F302, F303, F304, F305, F69

#### Linking a manager account to a payments profile (procedure)

1. Make sure you have admin or billing-only access on the manager account that will be linked [M].
2. In the payments profiles area of the Billing tab of the manager account, click the blue plus button, enter the profile's 12-digit ID, and select Send Request [M].
3. The request goes to admins of the manager account that holds link-management permission for the profile [M]. If you are also an admin of that approving manager, the link is approved automatically [M].
4. After approval, the profile may take up to 24 hours to appear in the manager account [M]. Once linked, the manager can view the profile, transaction history, budgets and invoices [M].

Not eligible for external linking: profiles on Sequential Liability, Loi Sapin or Mexican Liability, and profiles that fail the risk check [M].

Linking to reuse an existing profile when creating a child account: the option is rolling out gradually, needs admin access on both the manager account and the payments profile, and appears on the Billing Configuration page under the Payments profile section [M]. Linking a manager does not change the billing setup of existing child accounts that use that profile [M].

Unlinking (the part that stops ads): a manager can be unlinked only when zero accounts use the profile [M]. If child accounts still use it, the manager must be removed by contacting Google [M]. Unlinking a payments profile from a manager deactivates the billing setups of all Google Ads accounts using that profile, which stops serving for all of them, and those accounts need a new billing setup to keep serving [M].

Common mistake: unlinking first and fixing billing second. The order that keeps ads running is the reverse: to keep serving after unlinking a paying manager, change the account's billing setup before unlinking; for a monthly-invoiced account, first choose a new paying manager and link the account to a billing setup under it [M].

Sources: F21, F22, F25, F26, F27, F28, F29, F30, F31, F32, F41, F42, F43, F44, F45, F46, F47, F243, F245, F262, F263, F264, F265, F301

#### Changing who pays and changing the payments profile used

Moving an account to another paying party is a change of billing setup. Rules from the help pages:

- A linked manager account can change which payments profile pays for an Ads account [M].
- Change who pays is greyed out if the current or future payments profile is not linked to the paying manager account [M]. The existing-setup picker shows only setups linked to your manager account or one below it, and the new-profile picker shows only profiles already linked to your manager [M].
- For an internal transfer, the new profile must already be linked to your Ads Manager account [M]. The transfer must be started from the manager account that manages billing for the child account [M].
- The admin or primary contact of the destination profile or account receives emails to accept the transfer [M].
- The primary contact on the profile must approve changes made to it, though someone with an email address on the same company domain can also approve [M].
- To change the default for all invoices under a profile, the manager must be that profile's payments profile manager and you need admin access to it [M].
- Dual payment profile setups are no longer available for advertisers in Mexico, so an advertiser cannot be primary liable party with an agency as secondary; an agency that no longer wants to manage billing for such an advertiser can opt out as the secondary party by contacting Google [M].

Section 2.10 covers transfers in full.

Sources: F11, F12, F18, F40, F72, F73, F267, F268, F269, F270, F271, F272, F273, F274

#### Sequential Liability

[**Sequential Liability**](14-glossary.md#sequential-liability) is an agency billing arrangement with two payments profiles: the agency's profile is the one the account is billed to, and the advertiser's profile is liable for payment if the agency does not pay [M]. In the setup form these are the Agency payments profile and the Advertiser payments profile [M].

- Only advertiser profiles already linked to the manager account appear in the picker; if the advertiser profile is not yet linked, select Create or link an advertiser payments profile from its menu [M].
- Under a manager account with a Sequential Liability profile linked, a non-Sequential Liability billing setup cannot be created for its accounts [M].

Sources: F56, F57, F58, F59, F60, F61

#### Agreements: the Master Service Agreement

A **Master Service Agreement (MSA)** is the contract governing monthly invoicing. It is set at the payments profile level and must be accepted by a payments profile admin [M]. It can be created during billing setup in Google Ads [M]. In Vietnam, invoicing customers who re-sign in VND are recommended to accept a new MSA with Google Vietnam Company Limited for their existing profile [M].

Sources: F23, F24, F93

#### When a billing setup is deactivated or disconnected

A billing setup is deactivated if the Google Ads account is canceled or the payment profile is deleted, and changes to the paying manager or to payment-profile linking can also deactivate it [M]. For monthly invoicing, a setup can be deactivated, for example when the account is unlinked from its paying manager, or when an account has not served ads for an extended period; after deactivation a new billing setup must be created [M]. Unlinking an account from its paying manager, or changing the manager structure above it, stops ads immediately because the setup is deactivated [M]. Monthly invoicing requires the account to be linked to a paying manager [M]. If a profile is linked to an under-18 user, ads stop serving and billing stops after the current cycle, though the account is not suspended [M].

Fix path, as the help pages give it:

1. Check the setup status under Settings in the Billing menu [M].
2. If the error says the setup is deactivated, select Setup billing in the message card [M]. The Complete billing setup action opens the setup page to finish remaining steps [M].
3. If you cannot create a new setup, contact support and request billing setup creation [M].
4. A new setup cannot be created until the outstanding balance on the previous one is paid; after paying, return to Google Ads and refresh before setting up billing again [M].
5. A profile deleted at customer request becomes permanently closed after 30 days. To create a new setup after a recent deletion, the previous profile must first be re-enabled, which requires contacting support; if a balance is owed on it, pay in the Google payments center first [M].
6. If new setups cannot be created at all, running ads again requires a new Google Ads account [M].

After a disconnected setup is restored, you may need to manually re-confirm the payment profile link before ads serve [M]. The restore process reports statuses: Advertiser review needed means verify settings before resuming; Failed cleanup or a failed step means review the Action during cleanup column and do those steps manually [M]. To stop ads deliberately, pause campaigns instead of removing the payment method [M].

Sources: F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F14, F131, F132, F133, F134, F136, F244, F287, F292, F293, F294, F295

#### Payment methods, backup methods and the first payment

The primary payment method is the one charged first. To make a method primary, use its Actions dropdown and select Set as primary payment method [M]. A backup method is charged automatically if the primary fails; set it from Actions in Settings, Billing, via Set as backup payment method [M]. Google recommends a backup so ads keep running, and a reminder alert shows at the top of the Billing page until one is added [M]. When the primary method is replaced, past-due balances are charged to the new primary [M]. If you paid off a balance with a new method you must still retry the primary method [M]. Payment terms are typically 30 days, depending on country [M].

From 1 October 2022, American Express, Diners and Discover cards are not supported for payments on Google Ads [M]. Section 2.3 covers payment methods in depth.

Country and currency generally decide which payment methods and settings are available [M]. Some may be temporarily unavailable while Google reviews account eligibility; one requirement for a temporarily unavailable method to open up is $200 USD of payments with an available method; Google emails when one becomes available, and an advertiser can apply for faster access [M]. The option to switch payment settings may not be present in every account [M].

Local method details given in the help pages (as of December 2026):

| Method / market | Detail |
|---|---|
| iDEAL | Minimum 10 euros [M] |
| BPAY (Australia) | Greater than AUD 10; credited in 2 to 3 business days [M] |
| Boleto bancário (Brazil) | Minimum 40 BRL; payable on the day generated or scheduled, expires after 8 days; processed in about 3 business days; existing Brazil customers paying by card, PIX or Mercado Pago cannot use Boleto [M] |
| Convenience store (Japan) | 11-digit Pay ID to write down or print; maximum JPY 300,000; credited usually within 3 business days; Pay Easy ATMs do not accept cash above JPY 100,000 [M] |
| Banelco / PagoMisCuentas (Argentina) | Typically 3 to 5 business days; payments billed through Google LLC [M] |
| DineroMail (Mexico) | Balance updates in 3 to 5 working days; minimum 100 MXN [M] |
| 7-Eleven / OXXO (Mexico) | 8 MXN convenience fee on top of the amount paid [M] |
| UPI (India) | Prepayment currently only in the Android Google Ads mobile app; typically 2 to 5 business days; pay again before the prepaid balance runs out [M] |
| PayPal | Needs a PayPal account linked to Google Ads and pop-up blocker disabled; minimum prepayment $10 USD or $20 AUD, 10 EUR in Spanish and German sections, 10 GBP in Google Ads, or 10 USD or 600 PHP; to fix a broken link, remove PayPal in Settings, retry the payment and re-link [M] |
| ASSIST, YooMoney, Qiwi (Russia) | Minimum prepayment 100 RUB each [M] |
| Vietnam e-wallets | KYC (Know Your Customer identity check) with the e-wallet company required for all users from 1 January 2025 [M] |
| Cheque | Up to 5 business days after Google receives it to update the balance [M] |
| LGU+ (Korea) | Payment steps tell the user to use Internet Explorer [M] |

PayPal minimums differ by page and market; the help pages list several figures (10 USD, 20 AUD, 10 EUR, 10 GBP, 600 PHP), and no page found reconciles them into one table, so use the one shown for your country when you pay.

Proof of payment (needed for a support claim when a payment does not appear): it must be in an uneditable format such as .jpg, .gif, .png or .pdf, show a payment effective date in the past and a completed status, and ideally show all transactions from 5 days before to 5 days after the payment [M]. For wire transfers the status must confirm the transaction was already executed [M]. A proof of boleto payment must be legible and include the Customer ID and name [M]. Include the 12-digit profile ID, account ID, invoice numbers and amounts [M]. The billing team replies within 48 hours of a form submission; if the account is still not reactivated 48 hours after payment is received, email collections@google.com with that information [M]. Billing investigations can take 10 to 15 business days [M]. When underpaying to use an unapplied credit, the underpayment must match exactly or the credit cannot be applied [M]. Unapplied payments or adjustments are checked under Billing, Summary [M]. The beneficiary account number for bank transfers is under Settings in the Billing menu, in the field Beneficiary account number [M].

Sources: F17, F65, F68, F70, F71, F117, F118, F119, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F135, F137, F158, F157, F159, F165, F166, F187, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F202, F203, F204, F205, F206, F207, F208, F209, F210, F211, F212, F213, F214, F216, F217, F223, F224, F225, F156, F251, F252, F253, F254, F116, F266, F69

#### Tax status and country tax fields at sign-up

At billing sign-up you must confirm account type, purpose of use and tax status [M]. These three are permanent after billing sign-up: they cannot be changed [M]. The tax status is shown in the Payments profile under Settings in the Billing menu [M]. If you cannot update tax information, ask the profile admin for admin or edit permission [M]. Section 2.6 covers taxes in depth; the following are the sign-up facts that cannot be undone or that need a country-specific action.

| Country | What the help pages say |
|---|---|
| Russia | Choose Personal, Individual entrepreneur or Business tax status at setup; accounting documents are provided only for Individual entrepreneur or Business [M] |
| Ukraine | Tax status cannot be switched once chosen; changing it needs customer support and a new payments profile; status shows in Payer details; Personal status customers need not countersign electronically signed documents; the signed hard copy of the terms is sent automatically after the first payment; hard copies and VCHASNO deliveries are signed and stamped for Individual entrepreneur and Business [M] |
| China | Individual accounts receive e-Fapiao (an electronic tax invoice) by email to the primary contact; local e-fapiao invoices go to the primary contact within the 15th business day of the following month; if one is missing, keep the primary email current [M] |
| Argentina | Tax requirements differ between invoicing and prepay settings; without admin or edit access you cannot change tax info; the GRT Perceptions rate is listed under "Alicuota de percepcion" in the ARBA lookup for Buenos Aires city [M] |
| Colombia | Confirm whether you are registered under Regimen Comun and provide documents if applicable [M] |
| Italy | Split-payment eligibility is checked against Fiscal Code, so add it; public administration customers can mark the profile as PA with a 6-digit Codice IPA and CUP or CIG codes [M] |
| Canada (Quebec) | Quebec Sales Tax is 9.975% for customers who have not added a QST registration number [M] |
| India | Other advertisers enter GSTIN under Billing & payments, Settings, India Tax info [M] |
| Tajikistan | Organization accounts with Business tax status enter their TIN if they have one [M] |
| Nepal | Individual-account users using services for business with a Nepal PAN select Individual Entrepreneur [M] |
| Other (Uganda, Zambia) | Tax info fields sit under Payer details on the Settings page [M] |

The GUI title is the company name in the payments profile and can be edited any time in Settings [M]. Terms and conditions PDFs are available within 48 hours after account creation in the Payments Profile section under Billing [M]. Ukrainian pro forma invoices are stored and downloadable only for accounts with legal entity or individual entrepreneur tax status [M].

Sources: F142, F143, F144, F145, F146, F147, F148, F149, F150, F152, F138, F139, F140, F167, F168, F169, F170, F171, F172, F173, F175, F176, F177, F178, F179, F180, F181, F182, F183, F184, F185, F215

#### Contacts, notification email and billing documents

Billing documents linked to the profile are also in the Google payments center, which holds comprehensive historical payment records [M]. After a billing setup change or a transfer to an agency, older documents may not show on the overview page; to see them, open Billing transfers and click the setup name [M]. Administrative-only billing emails cover essential items such as potential account suspension and requests to approve new product accounts [M]. You can set purchase-order (PO) numbers if you have Admin, Standard or Billing-only access to the paying manager [M]. To change the FIFO (first in, first out) setting, which governs the order in which payments are applied, open Payments profile, then Settings, then the Automatically Apply Payments section [M]. A remittance email should have a subject line reading Remittance, your company name and the total payment amount [M]. Section 2.15 covers contacts in full.

Sources: F34, F35, F36, F141, F154, F233, F232, F259

#### Monthly invoicing eligibility and the profile that results

[**Monthly invoicing**](14-glossary.md#monthly-invoicing) is the arrangement where Google bills a credit line each month and you pay the invoice within payment terms [M][I]. Without a dedicated Google representative, you apply by filling out the Change payment setting or payments profile linking form [M]. After approval, the payments profile ID is 12 digits [M]. In bulk uploads, Manager ID must be the paying manager ID associated with the Payments account, and Payments Profile ID must be the 12-digit ID of the profile legally responsible for the account's costs; the uploading user needs the same permissions as for doing the action manually [M].

Sources: F221, F246, F248, F249

#### Special campaign types with their own billing notes

Cost-per-hour billing is used only for YouTube Masthead campaigns sold through a Google Representative, and cost-per-flight only for YouTube Sponsorships (Share of Voice) campaigns sold the same way; a flight spanning several billing periods has its flat fee prorated by the hours in each month [M]. Pay-per-lead campaigns use Google Ads Billing for onboarding; every business must link and keep a verified, active Google Business Profile, the profile used for the Business Registration check must be an organization profile, and required checks must be completed within 30 days of creating the campaign and setting up billing [M]. Linking a Business Profile needs access to the profile; the login email needs Admin permission in Google Ads and Manager or Owner status in Business Profile; the business name must be 80 characters or less and the profile URL no more than 35 characters; changing the Business Profile password does not require relinking; backend updates can take 48 to 72 business hours to sync [M]. Up to 100 additional images can be uploaded on top of the top 20 photos pulled from Business Profile [M].

Advertisers are responsible for making sure campaign location targeting serves ads only in intended jurisdictions [M].

Sources: F37, F50, F51, F52, F53, F54, F55, F160, F161, F162, F163, F164, F227, F228, F229, F291

### 2.2 Payment settings

A **payment setting** is the rule that decides when your advertising costs turn into money leaving your account: automatically after ads run, manually before ads run, or once a month against an invoice [M]. In a given country Google Ads has three main payment settings: postpay, prepay and monthly invoicing [M]. Which of them you see depends on your billing country and on whether you qualify [M]. This section compares the three, then covers the rules that surround them (how to switch, what each setting changes in billing screens, taxes and documents).

Sources: F371, F480, F549

#### The three settings side by side

| | [**Postpay**](14-glossary.md#postpay) (called automatic payments in the interface) | [**Prepay**](14-glossary.md#prepay) (called manual payments) | [**Monthly invoicing**](14-glossary.md#monthly-invoicing) |
|---|---|---|---|
| When you pay | Automatically after ads run [M] | Before ads run, by adding funds yourself [M] | Against an invoice, within the time agreed with Google [M] |
| What triggers a charge | The first day of each month, or when costs reach your payment threshold, whichever comes first [M] | You decide when to add funds; costs are deducted from the balance [M] | The invoice; you pay it by the due date in the terms you accepted [M] |
| What happens when money runs out | Nothing stops delivery: the card is charged again [I] | Ads stop when the prepaid balance is used up [M] | Not stated as a balance; you are limited by a credit line (see below) [M] |
| Who can use it | Available by billing country [M] | Not available in many countries [M] | Only businesses that meet requirements and are approved [M] |
| Payment methods | Credit or debit card; no prepaid cards; PayPal limited [M] | Cards, plus regional methods such as UPI, NetBanking, BPAY [M] | Mostly wire transfer or check, varying by country [M] |
| Account structure | Payments profile created automatically with the Google Ads account [M] | Same [M] | Needs a manager account linked to a payments profile created on request [M] |

A **payments profile** is the record of who pays: the business name, address, tax details and payment methods stored in Google's billing system and attached to one or more Google Ads accounts. With postpay or prepay it is set up automatically when the Google Ads account is created, whereas a payments profile for monthly invoicing has to be requested by contacting Google [M]. Most postpay and prepay customers can reuse one payments profile across several Google Ads accounts, and all monthly invoicing customers can [M].

Sources: F361, F362, F363, F371, F378, F383, F385, F387, F377, F409, F482, F500, F527, F531, F532, F533, F534, F536, F537, F485, F486

#### Postpay (automatic payments)

**Postpay** means you pay after your ads have run: Google Ads accumulates your costs and then charges your payment method automatically [M]. In the product this is shown as **automatic payments**: the platform charges your saved payment method without you doing anything, which is why the setting also needs a payment method that can be charged repeatedly [I].

**Why the system behaves this way.** Google lets ads run before collecting money, so it limits its risk by capping how much unpaid cost can build up. That cap is the **payment threshold**: a currency amount at which accrued (accumulated but unbilled) costs trigger a charge even if the month has not ended [M]. A charge therefore happens on whichever comes first: the first day of the month, or the moment accrued costs reach the threshold [M]. Google Ads can charge at the threshold only for accounts on postpay [M].

**How the threshold grows.** A new postpay account starts with a low threshold; the help page's example uses $50. Each time the account reaches its threshold before the month ends, the threshold rises, up to a highest threshold [M]. In the page's example the sequence is $50, then $200, then $350, then $500 [M]. The threshold can also rise automatically based on the account's spending and activity [M]. After a change of payer, the threshold may change [M].

Worked example [I], using the page's sequence and an invented spending pattern:
1. A new account has a $50 threshold. By the 6th of the month its accrued cost is $50, so the card is charged $50 and the threshold becomes $200.
2. By the 15th, costs since that charge reach $200: the card is charged $200 and the threshold becomes $350.
3. On the 1st of the next month, whatever has accrued since the last charge (say $120) is charged, even though the threshold of $350 has not been reached.
4. Total charged: $50 + $200 + $120 = $370 across three charges.

The amount billed can be slightly above the threshold when costs accrue quickly [M]. For example, if costs jump from $190 to $212 between two checks on a $200 threshold, the bill would be about $212 rather than exactly $200 [I].

**Where it appears in the product.**
- Billing > Summary: the **Next automatic payment** card shows the next possible charge date and the threshold amount, and the **Balance** card shows the unpaid amount that will be charged on that date or when the threshold is reached [M].
- Billing > Settings > **How you pay**: where eligible accounts can switch setting or change the payment threshold [M].
- No email or notice is sent when the threshold increases, so you have to look at the Summary page yourself [M].

**Rules for payment methods on postpay.**
- Every postpay account must have one payment method designated as primary [M]. A backup payment method is only a fallback: it does not change the billing threshold or the payment schedule [M].
- Prepaid cards are not accepted for postpay [M]. Postpay cannot be set up with a debit card [M]. Credit cards work for postpay and prepay only if the card company or bank has approved them for international use [M].
- A card needs to be verified only once; once registered it works for both postpay and prepay [M].
- PayPal can be used for postpay or prepay, but is temporarily unavailable for new Google Ads accounts on postpay and cannot be added to existing accounts on it (as of December 2026) [M].
- FPX (Malaysian online banking) payments are not automatic, so the outstanding balance must be paid manually when the threshold is reached or on the 1st of the month, whichever comes first [M].
- In India, postpay is limited to ₹15,000 and requires an e-mandate (a recurring-payment authorization under Reserve Bank of India rules) set up for the card [M]. Existing customers had to set this up before October 1, 2021 to avoid failed payments [M]. A related page said Visa or Mastercard users needed one manual payment with existing card details before 30 September 2022 so Google could store the card in the new format, or the card would be removed [M].

**Starting ads.** With postpay, new ads and campaigns can run as soon as the account is activated and billing information is processed, so pause campaigns that should not start immediately [M].

**Prepaying while on postpay.** A postpay account can still make a manual payment; it is used for future clicks and reduces or delays the next automatic charge [M]. A prepayment made close to a postpay due date can sometimes result in being charged twice [M]. A negative balance on postpay appears only if you paid more than your previous balance, and the Billing Summary then shows "You have a credit" [M].

**Common mistakes.**
- Assuming the threshold stays at its starting value, or that Google will warn you when it rises [M].
- Making a manual payment right before an automatic charge and not checking the Summary page afterwards [M].
- Using a prepaid or debit card for postpay [M].

**Timing: pages that do not agree.** Most billing pages say the charge happens on the first day of each month or at the threshold, whichever comes first [M]. One help page describes it as accrued costs charged automatically after 30 days or at the billing threshold [M]. A platform page states that on postpay with a bank account you are billed 30 days after your last automatic payment, or when costs reach the billing threshold, whichever comes first [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)). No page found says which wording governs for other setups when the two differ, so treat "first day of the month" as the more frequently stated rule and check the Summary page's displayed date for your account [I].

Sources: F313, F314, F315, F319, F320, F321, F335, F361, F362, F385, F386, F387, F388, F410, F427, F428, F450, F451, F459, F463, F464, F465, F466, F467, F468, F469, F470, F471, F472, F473, F474, F482, F485, F486, F488, F489, F496, F497, F500, F501, F502, F357

#### Prepay (manual payments)

**Prepay** means you pay Google before your ads run, and accrued costs are deducted from that payment [M]. In the product this is **manual payments**: nothing is charged automatically; you add the funds yourself [M]. Ads run only while the account has money to pay for them, and they stop when the balance is used up, so the balance must be checked regularly [M]. With prepay, ads run only after funds have been added [M].

**How to add funds.** Open Billing > Summary and select **Add funds** [M]. The Summary tab shows the last payment and available funds [M]. For prepay accounts the Payment methods section also shows the most recently used method [M]. Smart campaigns have no activation fee, but prepay may have a minimum transaction amount [M].

**Low-balance warnings.** Google emails you when the balance has less than 7 days of advertising funds left (about a week of budget) and again when it is gone [M]. Worked example [I]: if your campaigns spend about $100 a day and the balance is $650, that is 6.5 days of funds, so the warning email should fire; at $100 a day, the balance is gone after 6.5 days unless you add funds.

**Minimums and methods by region [M].**
- Convenience store, Pay Easy and similar methods: minimum manual payment JPY 1,000 [M].
- NetBanking (India): minimum 500 INR, and you should make another NetBanking payment before the current one runs out so ads keep running [M].
- BPAY (Australia) can be used only with prepay [M].
- UPI prepayment requires the account to be on the prepay setting [M].
- A RuPay credit or debit card can be added for prepay only after account signup is complete [M].
- The page also says that on the prepay setting only debit cards can be used; it does not say in which countries this applies, and another page says credit cards work for postpay and prepay if approved for international use [M].

**Adjustments and overruns.** On prepay, credit adjustments raise the account balance and debit adjustments lower it, the opposite of postpay and monthly invoicing, where a credit lowers the amount owed and a debit raises it [M]. Google Ads can occasionally deliver slightly more than the prepaid balance (an overrun); the overrun is credited back, and this credit appears only for prepay accounts [M]. When an adjustment arrives on prepay, it may be applied only after the payment is fully spent, which can leave an open balance [M].

**Common mistakes.** Letting the balance reach zero (campaigns stop) [M], and adding only the bare minimum of a promotion's spend requirement (see the promotions paragraph below).

Sources: F325, F360, F359, F358, F363, F377, F378, F379, F380, F381, F382, F383, F384, F425, F452, F460, F475, F476, F483, F494, F495, F498, F504, F515, F517, F548, F567, F568

#### Where prepay is not available

Prepay is not available everywhere. The help pages list the following as examples [M]:
- Hong Kong and Japan [M].
- The United States and Canada [M].
- France, Germany, Ireland, Italy and other listed European countries [M].
- Armenia, Bahrain, Iraq, Israel, Jordan, Lebanon, Qatar, Saudi Arabia, Tajikistan, Turkmenistan and the United Arab Emirates [M].

Where prepay is not offered, new accounts cannot choose it, existing postpay accounts cannot switch to it, and postpay (or monthly invoicing if eligible) are the only supported settings [M]. If you are on prepay and it stops being offered in your country, you can move only to postpay and cannot switch back [M]. For Russian billing addresses, the help pages say only prepay and monthly invoicing are offered (as of December 2026) [M]. Switching from postpay to prepay is possible only in countries where prepay is available [M].

Sources: F364, F365, F374, F375, F461, F487, F490, F491, F492, F493, F499, F507, F508, F509, F510

#### Switching between postpay and prepay

1. Open **Billing** > **Settings** [M].
2. Open the **How you pay** section [M].
3. If you are eligible, use the switch button (**Switch to prepay** or **Switch to postpay**) [M].

Limits and caveats:
- There is a limit on how many times an account can switch between postpay and prepay [M]. The pages do not state the number.
- Switching may not be available in every account [M].
- When both settings are available for the account, you can switch directly in Google Ads; in some cases switching requires creating a new payments profile [M].
- Another route is the Billing configuration page: choose a new setup with a different payment method, then pick Postpay or Prepay under How you pay [M]. When creating billing setup for a new account, you choose Postpay or Prepay in the same place [M].
- Switching multiple accounts to postpay is handled by contacting Google Ads, not by bulk upload [M].
- Under How you pay, eligible accounts can also change the payment threshold [M].

Sources: F326, F348, F366, F367, F462, F484, F505, F506, F541, F551, F552, F557, F550

#### Monthly invoicing

**Monthly invoicing** is a payment setting in which Google sends invoices for the month's advertising costs and you pay them by wire transfer or check within an agreed time, instead of paying by card [M]. It is the setting that depends on a **credit line**: the maximum unpaid balance across all monthly-invoiced accounts you are responsible for [M]. Some businesses qualify for a Google credit line, which enables monthly invoicing [M]. After approval you are assigned a credit line [M]. It gives centralized billing management across multiple Google Ads accounts and other Google products [M]. Monthly invoicing is offered to eligible customers contracting with Google Ireland [M].

**Eligibility.** The help pages give these as examples of requirements, not a complete list [M]:
- The business is registered for at least one year [M].
- The Google Ads account has been active and in good standing for at least 6 months [M].
- Spend of at least $5,000 USD in any 3 of the last 12 months, which can vary by country [M]. Spending on previous accounts does not currently count, even for the same business [M].
- The account is linked to a manager account [M].

Google also checks the business name, address and tax information before approving [M]. A D-U-N-S number (a business identifier issued by Dun & Bradstreet) is not required, but may speed up assessment and may be requested during application or advertiser verification [M].

**How to apply.** Pages differ on the first step: one says to contact your Google Ads account manager or sales representative [M]; another says to contact Google [M]; another says getting a credit line requires an application, and eligibility is checked from it [M]. If you have an existing credit line and want to use it on a new account, first link your manager account to your Payments profile [M].

**Structure.** Monthly invoicing requires a manager account [M]. The manager account must be linked to a payments profile when one of its client accounts applies [M]. For monthly invoicing, billing information sits at the manager level, so it cannot be managed at client level [M]. Setup is completed by signing in to the paying manager account as a standard, admin or billing-only user; admin access is not required [M]. A payments profile that is on prepay or postpay is not eligible for external linking to a manager account [M]. At most 1,500 accounts per week can be set up using a monthly invoicing payments profile, versus 15 per week with an automatic or manual payments profile [M].

**If you unlink.** An account on monthly invoicing that is unlinked from the manager that pays for it stops serving ads immediately [M]. Changing managers does not change billing for prepay or postpay accounts [M].

**Switching to monthly invoicing.** If you switch from postpay to monthly invoicing, you must first pay any outstanding balance [M]. Billing setup can be completed either by continuing with monthly invoicing or by switching to prepay or postpay [M]. Promotional offers must be entered after monthly invoicing is set up: if invoicing is set up after the offer is entered, the offer is invalidated and its amount is lost [M].

**Paying invoices.** Payments must follow the terms you accepted when you enrolled [M]. Most advertisers can pay by wire transfer or check; methods vary by country [M]. A **FIFO** (first in, first out) automatic payment application setting decides whether a payment is applied to the oldest invoice first; it can be switched on or off, but the toggle is not available in Argentina, India, Indonesia and Mexico [M]. With FIFO off, you submit remittance information through the payment application form [M]. Unapplied payments are a monthly-invoicing topic; prepay and postpay accounts have a separate article for declined payments [M]. Consolidated billing requires paying with monthly invoicing and a manager account linked to a payments profile [M].

**Other details.**
- For prorated monthly invoicing, the billable unit on invoices is the hour [M].
- Monthly invoicing accounts in Mexico must bill the advertiser as the primary financially responsible party [M].
- Advertisers on a dual setup receive a monthly email titled Ads Campaign Report [M].
- PO (purchase order) numbers cannot be added to individual campaigns, ad groups or accounts on postpay or prepay [M]. A PO number change not eligible for automatic regeneration is reviewed within 2 business days [M].
- Use the billing support form meant for monthly invoicing only for invoice payments and suspensions on monthly invoicing accounts; postpay and prepay use another form [M].
- If your account stops after a failed payment, check your bank balance, then make a manual payment or update the primary payment method to restart ads [M].

Sources: F317, F318, F323, F324, F336, F337, F338, F339, F346, F347, F368, F369, F370, F389, F390, F409, F414, F415, F426, F449, F453, F454, F455, F456, F457, F458, F478, F479, F511, F512, F513, F518, F520, F521, F522, F523, F524, F525, F526, F527, F528, F529, F530, F531, F538, F539, F540, F542, F543, F553, F554, F558, F561, F562, F563, F569

#### Where each setting shows up in billing screens

| Item | Prepay and postpay | Monthly invoicing |
|---|---|---|
| Overview | Billing overview available only on prepay or postpay [M] | Not available [M] |
| Summary tab | Last payment, next postpay date and available funds [M] | Not applicable |
| Transaction history | Billing activity table; filter Type to Adjustments [M] | Transactions page under the Billing menu: past payments, credits, adjustments and costs [M] |
| Adjustments | Overdelivery credits, promotional codes and invalid click credits appear in the Adjustments section of the month card on Summary [M] | Transactions page [M] |
| Documents | Statements and local tax billing documents, where applicable [M] | Invoices, debit memos and credit memos [M] |
| Payments profile section | Editable with Admin or Edit permission on the payments profile [M] | Called Payments profile and cannot be edited directly [M] |
| Contact changes | Edit in billing settings | Business address or phone number changes require contacting Google [M] |

The page that lists transaction history applies only to customers on monthly invoicing [M]. The billed cost report also applies only to monthly invoicing customers [M]. In Settings you can add a payment method or assign a backup credit card for prepay or postpay accounts [M].

Sources: F330, F340, F341, F342, F343, F344, F345, F376, F514, F515, F516, F535, F544, F545, F546

#### Invoices and statements by setting

- **Monthly invoicing:** invoices are found by signing in to the paying manager account (or a manager above it) and choosing the Billing icon, then the Documents tab [M]. There are 3 ways to receive an invoice [M]. Documents for the previous month are emailed within 5 business days of the start of each month, if the email address is verified [M]. For email-only invoices, remove mail addresses and add an email invoice address in Settings [M]. A hard copy is requested by choosing the arrow next to the document and selecting Reprint [M]. For documents other than the usage VAT invoice and Act of Acceptance, a corrected version requires contacting Google [M]. Electronic-only delivery, if already registered with DiaDoc, is enabled by checking a box in Settings [M]. To view the Documents tab or change settings you need Admin, Standard or Billing-only access to the paying manager account [M]. To change the bill-to address on an invoice, the change must be made at least 15 days before the end of the month [M].
- **Postpay:** Google does not mail or email statements or local tax invoices unless you use monthly invoicing [M]. Postpay invoices are based on click costs accrued in the month, not on payments made [M]. Accounts created before 2023 were billed by Google LLC, so local tax documents are not available to them [M].
- **Prepay:** an invoice is generated each time a prepayment is made [M].
- A prepay or postpay customer whose payment started over 2 weeks ago still does not appear after checks should contact Google [M].

Sources: F391, F392, F393, F394, F395, F396, F397, F398, F399, F401, F402, F403, F404, F406, F407, F408, F413, F416

#### Taxes and tax documents by setting

Tax handling follows the payment setting, as these examples from the help pages show [M]:

| Country or case | Postpay | Prepay | Monthly invoicing |
|---|---|---|---|
| Ireland | VAT added to costs once at month end and paid with next charge [M] | VAT subtracted from the balance once at month end; two sets of invoices (one at prepayment, one at month end) [M] | Not stated |
| Mexico | 16% IVA added to all transactions [M] | 16% IVA deducted from every prepayment [M] | 16% IVA charged [M] |
| China | Not stated | 6% VAT deducted from the prepayment amount [M] | Not stated |
| India | Taxes assessed and charged once a month, at month end [M] | Same [M] | Contact account manager or Google to submit GSTIN [M] |
| South Korea (KRW) | Not stated | Not stated | 10% VAT on monthly costs [M] |
| Argentina | Not stated | 21% VAT set aside from all advertisers' manual payments [M] | Not stated |
| Taiwan | GUI (government uniform invoice) only if criteria are met; card payments carry no VAT and no GUI [M] | Same; a GUI issued per prepayment [M] | Not stated |
| Hawaii (US) | Taxes assessed and charged at month end [M] | Same [M] | Not stated |

Tax identification numbers for monthly invoicing generally must be sent to Google: Uganda (TIN), Bangladesh (BIN), Vietnam (Vietnam Tax Code) via support; Egypt VAT-registered customers submit TRN and UIN through a form [M]. Monthly invoicing customers in general must contact support so the payments profile can be updated [M]. For Vietnam on automatic or manual payments, the code goes in billing settings instead [see the hypotheses below, which relay assistant answers].

Certificates and forms [M]:
- W-9 or W-8BEN-E (US tax forms): on prepay or postpay, requests go to collections@google.com; on monthly invoicing, through Contact Support [M].
- Washington state tax exemption certificates go through the Washington Sales Tax Exemption Form on any setting; elsewhere in the US, prepay or postpay accounts upload the certificate using the steps in the article [M].
- Indian TDS certificates (tax deducted at source) for prepay or postpay go to eps-tds@google.com as an e-signed file or signed PDF scan; monthly invoicing accounts must send a digital copy [M].
- Indonesian Bukti Potong slips go to eps-wht@google.com [M]. For other countries, withholding certificates go to collections@google.com [M].
- If no business registry match is found or the name does not match, the advertiser must upload manual proof of registration [M].

Sources: F372, F373, F417, F418, F419, F420, F421, F422, F423, F424, F429, F430, F431, F432, F433, F434, F435, F436, F437, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447, F448

#### Surcharges, promotions, refunds and billing transfers by setting

- **Surcharges:** on postpay and monthly invoicing, surcharges are added once at the end of the month and paid with your next charge; on prepay they may be taken from your next prepayment if added after your balance is spent [M].
- **Promotional offers** work differently by setting [M]. With postpay, the promotion must be redeemed before its expiration date; credits apply only to future costs, not to costs accrued before the credit; costs incurred before a credit is received, or after it is used up, are charged to the payment method [M]. With prepay, redeem it by the expiration date and then meet the offer's spend requirements; paying a little more than the requirement is recommended because ads may stop before the credit is fully used, and leftover credit may never be used when the cost per click is higher than the remaining credit [M]. For monthly invoicing, the account must be set up for invoicing before applying for an offer [M].
- **Refunds:** active-account refunds require the account to be on postpay or prepay [M].
- **Automatic rebill after a billing transfer:** if the transfer date is in the past, open invoices may qualify for automatic rebill [M]. It applies only to invoices issued no more than 2 months ago, when the transfer date is the 1st of the month, to invoices that are fully open (no credit notes or payments applied) and issued to the previous agency, and only to invoices issued by Google LLC, Google Ireland Ltd. or Google Asia Pacific Pte. Ltd. [M] The billing transfer article applies only to monthly invoicing [M]. Manual campaign or account edits made while the clean-up decision is pending are not saved [M].
- **Unlinking a payments profile:** admins of a manager account can unlink a Payments profile only when it is on postpay or prepay [M]. Automatic link-management permission requires an active manager account with sub-accounts that spent in the past year; Google reviews it approximately every 6 months [M].

Sources: F327, F328, F329, F331, F332, F333, F334, F346, F347, F349, F350, F351, F352, F353, F354, F355, F356, F555, F556, F559, F560, F564, F565, F566

### 2.3 Payment methods

A **payment method** is the card, bank account or local payment service that Google Ads uses to collect money for your advertising. Every account is tied to a [**payments profile**](14-glossary.md#payments-profile), which is the shared record (business name, address, tax details, payment methods) that Google keeps for paying for its products. This section explains which methods exist, which one is charged when, what each method needs, and how long each takes to arrive. As of December 2026, the list of methods you see depends on your country, your account currency and your payment setting, so the tables below describe what the help pages say exists, not what your account will offer.

#### The primary and backup payment method

The **primary payment method** is the one Google Ads charges. A card or bank account that you have added to the account is not charged unless you assign it as primary. [M] Every account must always have a primary payment method, and you can add others. [M] A credit card can be changed or removed only while another payment method stays linked. [M] A card that is currently primary cannot be removed until you add another method and set that one as primary. [M] If the card or bank account number changes, the help pages say to add the new number as a new payment method and remove the old one, not to edit the old entry. [M]

A **backup payment method** is a second method that Google charges only when the primary method is declined, so that ads keep running. [M] Rules for the backup:

| Rule | What the help pages say |
|---|---|
| What can be a backup | Only credit or debit cards, where available. Bank accounts cannot be a backup. On postpay accounts, only credit cards. [M] |
| How many | One at a time. [M] |
| When it is charged | Only when the primary method is declined. [M] |
| If both fail | Ads may stop until a payment succeeds. [M] |
| International use | A backup card must be approved by its bank or card company for international use or it will not work. [M] |
| Upkeep | Keep the backup card valid and funded. Google strongly recommends having one so a declined payment does not stop ads. [M] |

Why the design works this way: Google charges after (or while) ads run, so a failed charge would otherwise leave Google unpaid for ads already shown. A second method lets the charge be retried at once without human action. [I]

Decision it drives: on postpay, add a backup credit card at setup. Common mistake: relying on a bank account as the only method, because a bank account cannot serve as the backup and bank payments take days to clear (see the processing table below). [I]

Sources: F704, F711, F712, F790, F837, F838, F747, F748, F749, F750, F765, F816, F817, F826, F908, F986, F982

#### Who may add or change payment methods

To add a payment method you sign in with a user that has admin access. [M] Changing payment methods requires the Admin or Edit Payment profile permission. [M] To manage billing and payment methods, your email must be on the payments profile with Admin with all permissions or Primary contact access. [M] Adding a method also requires agreeing to the Google Ads Terms and Conditions, and billing information must be entered before a Google Ads account can be created. [M]

The payments profile is shared. Editing shared details such as payment methods in Google Ads also changes them for every other Google product using that profile, and a method that works in Google Ads may not work for other products. [M] When an Ads account sits under a manager account that has a linked payments profile, all admin and billing users of the manager account can use that profile and its methods to set up billing for Ads accounts under it. [M]

Common mistake: assuming a Google Ads setting change stays inside Google Ads. Because the profile is shared, changing a card there changes it everywhere the profile is used. [I]

Sources: F839, F774, F658, F998, F997, F874, F875, F618, F619

#### Where payment methods appear in the product

Select the gear icon, then Billing, to open transaction history, payment settings, payment methods and the billing profile. [M] A payment method is added under Settings in the Billing menu, in the Payment methods section, with Add a payment method. [M] Billing information is entered in the Payer details card under Settings. [M] The Billing card is also on the Overview page of the Google Ads mobile app. [M] Credit or balance is checked on the Summary page of the Billing menu. [M] To pay with a new card at payment time, open the Pay with dropdown in Make a payment and choose Add a payment method. [M] A newly added card is made primary through Set as primary payment method in its Actions dropdown. [M]

Sources: F675, F763, F844, F815, F977, F621, F665, F781, F701

#### Why some methods are missing or grayed out

The methods offered depend on business address, account currency, payment setting and temporary availability. [M] Some methods cannot be used with currencies other than the country's official currency, or in a foreign currency at all. [M] Unavailable methods and settings appear grayed out and cannot be selected during first payment setup, when making a payment, and on the Billing settings page. [M] A temporary block can come from ongoing checks of account settings and activity meant to keep accounts secure and policy-compliant, and it generally lifts once Google reviews and confirms the account meets the listed requirements. [M] PayPal is missing when the account was set up as Eligible non-business, and the account's purpose of use cannot be changed once set. [M] Separately, campaigns for businesses located in embargoed countries or regions are not allowed even when the account owner is elsewhere, and people located in or ordinarily residing in embargoed places cannot create or use an account. [M]

Sources: F762, F840, F775, F836, F905, F906, F907, F806, F807, F656, F657

#### Prepay, postpay and monthly invoicing: which methods go with which

Two plain-words definitions first. With [**prepay**](14-glossary.md#prepay), you put money into the account first and ads draw it down; when the prepaid credit is used up, ads stop. [M] With [**postpay**](14-glossary.md#postpay), ads run first and Google charges your payment method afterwards. [M] A third arrangement, [**monthly invoicing**](14-glossary.md#monthly-invoicing), bills you on an invoice that you pay yourself by transfer or check; it cannot be paid by credit card, and checks take longer to process than wire transfers. [M] Payments you initiate yourself are [**manual payments**](14-glossary.md#manual-payments); charges Google collects without your action are [**automatic payments**](14-glossary.md#automatic-payments).

Postpay charge timing:

| Method on postpay | When Google charges | Notes |
|---|---|---|
| Credit card | Automatically, when advertising costs reach a set amount or 30 days after the last automatic charge, whichever comes first. [M] | To use a card on postpay, add it and set it as primary. [M] |
| Bank account (direct debit) | 30 days after the last automatic payment or when costs reach the billing threshold, whichever comes first. [M] | Processing can take several days. [M] |

Worked example (illustrative numbers, [I]): suppose the threshold is $500 and the account last paid on 1 March. If spend reaches $500 on 12 March, the charge happens on 12 March. If spend is only $180 by 31 March, the 30-day limit is reached and the charge is $180 on 31 March. The help pages do not state the threshold amount in the pages reviewed; it varies by account.

Prepay with a card is not available in the United States, the United Kingdom, Japan, Hong Kong or Australia, nor in further countries named in the same table rows. [M] Some payment methods can take up to a week before ads can begin running, and ads can start immediately or be delayed up to a week depending on the method's verification and processing time. [M] Making prepayments ahead of time can keep an account in a credit position. [M]

Sources: F674, F766, F767, F789, F780, F825, F870, F829, F830, F831, F832, F673, F976, F584, F769

#### The credit line

The **credit line** is the maximum total value of Google products and services you can use before payment is required. [M] Google updates it over time based on your spend levels and payment history. [M] It must cover all account costs, including costs not yet billed and invoices not yet paid, and also costs collected while the previous month's payment is being processed. [M] Ads may be slowed or stopped if payment terms or the credit line are exceeded. [M] The bill-to information in the account must match the company information used in the credit line application. [M]

Worked example: to spend $10,000 a month with 30 days to pay, the help pages say the line must be at least $20,000. [M] The reason is that a month of unbilled spend and the previous month's unpaid invoice exist at the same time: $10,000 + $10,000 = $20,000. [I]

Common mistake: raising the daily budget without checking whether the credit line still covers one month of spend plus the invoice outstanding. [I]

Sources: F702, F703, F871, F872, F873, F764, F999

#### Credit and debit cards

Accepted cards: credit cards and debit cards that carry the Visa or MasterCard logo. [M] Debit cards carrying the China UnionPay logo are also accepted in some countries. [M] The country row of the payment table decides which cards you may use; for example, one entry says a credit or debit card can be used only if chosen at account signup and approved by the bank for international use. [M] Google Ads accepts Visa and MasterCard credit cards. [M]

**One-time use (virtual) cards** are single-purpose card numbers issued by a bank. The help pages say they are accepted if they carry a Visa, MasterCard or China UnionPay logo, while one table row says only China UnionPay. [M] These two statements are for different country rows; check your own country row. Payments made with one-time use cards are credited almost instantly and ads start serving almost immediately. [M] When such a card reaches its expiration date or credit limit, generate a new card and enter its details for future payments, or the payment may be declined. [M]

Test charges and holds. Before a payment, Google checks with the card provider that the card has enough credit. [M] Google Ads may run a small test charge to confirm a card is valid. [M] One page says the test is a $1 debit against the pre-selected credit limit and is not actually charged. [M] Another says the $1 test amount is deducted from your payment, so a $300 payment results in a $299 charge on the card plus a $1 test charge. [M] That page also says to add $1 on top of the amount when paying with a one-time use card. [M] Worked totals ([I]): $299 + $1 = $300 reaches the account either way; if you add the extra dollar, you enter $301.

An **authorization hold** is a temporary reservation on the card that is not a real fee. Adding or updating a card may place one. [M] One help page says it clears in 3 to 7 business days; others say it drops automatically within a week with no action needed. [M] These do not conflict in practice: all describe about a week or less. [I]

Extra authentication. Cards from issuers in the European Economic Area (EEA) may need an extra step such as a one-time code. [M] In the European Union, Strong Customer Authentication (SCA, an identity check on the cardholder) is required to authenticate a card or payment. [M] In India, rules of the Reserve Bank of India (RBI) require online card transactions to use enhanced security, so the card must be registered and verified. [M]

Sources: F770, F776, F786, F828, F824, F771, F833, F710, F778, F1000, F1001, F1003, F707, F834, F708, F773, F777, F772, F585, F705, F760, F845, F706, F761, F646, F787

#### India card storage and the e-mandate

Because of RBI card storage rules, Google can no longer save card details in the previous format. [M] A Visa or Mastercard that cannot be saved in the compliant format must be re-entered for every payment. [M] RuPay cards stay supported, but RuPay, American Express, Discover and Diners Card details cannot be saved in the new format, and after 30 September 2022 Google stops storing them; you re-enter the card at each payment. [M] An **e-mandate** is a standing authorization on the card that lets recurring payments continue. Recurring payments should not be affected if one is set up. [M] If the issuer does not support a compliant encrypted e-mandate, recurring payments may fail and ads may stop serving. [M] If the card is not yet compliant, prepayments can continue until the e-mandate is set up. [M] To remove a saved card, find it under Payment methods in Billing settings. [M] After a saved card is removed, new payments require entering the details again. [M]

Sources: F594, F595, F596, F955, F956, F954, F597, F598, F957, F583, F599, F958

#### Bank accounts and direct debit

**Direct debit** means Google pulls the money from your bank account automatically after you authorize it. Setting one up requires saving the payment information and then verifying the bank account. [M] A newly added bank account must be verified before it can be used for online payments or direct debit. [M] For direct debit, the bank account must be set up for it and Google must be on the bank's billers list. [M] Bank accounts that only support disbursements, such as Payoneer, are not accepted. [M]

Timing for a new account: ads only run after the bank account is verified. [M] While it waits, a credit card can be used so ads show. [M] Pause campaigns if ads should not start the moment verification completes. [M] One way to make a new bank account primary is to verify a test deposit in it. [M] On postpay with a bank account as primary, a new primary method must be added before the old bank account is deleted. [M] When direct debit is primary because of policy or a denied invoicing application, credit cards may be removed as backup methods. [M] Bank accounts are added from Payment methods under Settings in the Billing menu. [M]

Sources: F810, F651, F652, F768, F811, F812, F813, F638, F900, F653, F815

#### Manual payments by transfer and local methods

When you pay manually, the transfer must match the instructions shown on the Make payments page. The Google bank account number shown there is 26 digits long. [M] The account number or IBAN (International Bank Account Number) you pay to must match the one in the payment instructions or pro forma invoice. [M] Wrong Google bank account details can send a transfer to another account, and Google cannot reverse it. [M] Wire transfers are allocated to accounts by the IBAN you paid to, so a transfer to another account's IBAN leaves transactions missing on your documents. [M] If a transfer went to another Google Ads account under the same legal entity, request the act of reconciliation for the account that received it. [M] Transfers need the correct beneficiary account number and branch code or the payment is delayed. [M] The date on a wire or check proof of payment cannot be in the future. [M]

Local methods named in the help pages (as of December 2026). Each is offered only in the countries whose help-page rows list it:

| Method and country | What the pages say |
|---|---|
| iDEAL | Typically credited within 2 hours, sometimes longer; contact Google if absent after 3 days; after a connection interruption, iDEAL or GlobalCollect payments can take up to 5 days to apply. [M] |
| BPAY | Needs a bank account in the BPAY network; contact Google if absent after more than 2 business days. [M] |
| Banelco and PagoMisCuentas.com (Argentina) | Minimum 30 ARS per deposit; a payment without the account's reference number cannot be matched and is lost; gives a local document, whereas international cards do not. Card payments are billed out of Google LLC because Google Argentina does not yet support local cards. [M] |
| Convenience store and Pay Easy | Contact Google if missing after more than one business day. Pay Easy ATM payments must be made at ATMs of Sumitomo Mitsui, Mizuho, Resona, Saitama Resona or Postal Saving banks. [M] |
| Boleto | The bank should not charge a processing fee; if it does, another local bank may be an option. [M] |
| NetBanking | Works only if your bank is on the TimesofMoney supported list; HDFC or IDBI payments fail unless Secure Access is enabled; add NetBanking as a payment method first; Google emails when 30% of funds remain. [M] |
| UPI | Needs a bank account registered for UPI; adding UPI as a method is recommended. [M] |
| LGU+ | On prepay: local credit card, online money transfer or virtual bank account; credited within 24 hours. [M] |
| FPX | Usable only on the postpay option. [M] |
| PayPal | A "No reason provided" error means check whether the payment arrived before paying again; an "Insufficient funds" message can also mean a PayPal restriction such as a daily limit was exceeded. [M] |
| YooMoney, Qiwi | One YooMoney account links to only one Google Ads account, and relinking removes the earlier link. Qiwi needs the phone number used to register it. [M] |
| ASSIST | Anyone with administrative or standard access can pay with a saved ASSIST bank card. [M] |

Virtual account number: found in Settings within Billing, in the field Virtual account number. [M]

Sources: F682, F823, F724, F827, F819, F735, F736, F725, F980, F841, F683, F684, F796, F685, F686, F782, F783, F784, F785, F689, F690, F979, F691, F693, F694, F695, F801, F802, F791, F792, F835, F808, F809, F821, F822, F818, F681

#### How long a payment takes to reach the account

The help pages give different figures for the same method on different pages. Both are shown.

| Method | Time stated |
|---|---|
| Credit or debit card prepayment | Clears almost immediately on one page; up to 24 hours on two others. [M] |
| Bank account prepayment | Up to 7 days to clear. [M] |
| Bank account or local payment method | 3 to 5 business days to process. [M] |
| Wire transfer, NetBanking, UPI, Google Pay and other prepayments | Up to 5 business days after initiation. [M] |
| NetBanking | Usually within 24 hours on one page; NetBanking or UPI within 48 hours on another. [M] |
| Re-enabled bank account (after a decline) | Payment normally processes within 4 working days; ads can run within 24 hours after processing. [M] |
| Newly verified bank account (balance outstanding) | Balance typically charged within about 5 working days. [M] |

Weekends and holidays do not count toward the processing timeframe. [M] Depending on method, a payment can take from 24 hours to a week or more. [M] When a payment is missing: contact Google if a transfer still has not shown after 2 business days (generic row), more than 5 business days (NetBanking, UPI), or more than 2 weeks. [M] If an invoice still shows open after the payment left your bank more than 5 business days ago, contact the collections team. [M] Keep records of each payment until it reaches the account. [M]

Sources: F698, F741, F788, F659, F740, F696, F799, F635, F639, F989, F697, F805, F800, F803, F743, F654, F779, F814

#### Proof of payment

If a payment does not appear, email the Google Ads collections team with proof of payment attached. [M] Valid proof is a bank confirmation that shows every detail the help page lists. [M] It must show the transfer date and, where possible, transactions for 5 days before and after the payment. [M] Black out sensitive details, especially the full bank account number and the middle 8 digits of a card number. [M] The pages reviewed do not list the full set of required details.

Sources: F738, F655, F680, F687, F688, F739, F793, F804, F820

#### Belarus

From 24 January 2025, affected Belarus accounts can self-update their payment form to a credit or debit card, and must do so to keep advertising. [M]

Sources: F676, F677

### 2.4 Declined payments

A **declined payment** is a charge that the card company or bank refuses to approve. Because the refusal is the bank's decision, Google Ads support cannot resolve a card decline; the card company or bank decides it. [M] The payment-method problem must be fixed with the bank or card company. [M] What you can do inside Google Ads is read the decline details, correct or re-add the method, and make a payment so ads run again.

#### Where you see a decline

The details of a declined payment (date, amount and, if available, the reason) are on the Billing Summary. [M] Open the Billing menu and select Summary. [M] Manager accounts show notifications that include payment alerts for declined and expiring cards. [M] The most critical alerts, such as no ads running, appear in a red bar at the top of the account screen. [M] Most payment alerts update throughout the day. [M] An alert dismissed in a manager account still shows to users who sign in to the individual account until it is dismissed there too. [M]

Sources: F964, F965, F969, F970, F891, F892, F895, F1008, F648, F968

#### What happens to your ads

After a declined payment, ads may stop running until the payment goes through. [M] Some qualifying accounts keep running briefly after a decline. [M] If both primary and backup methods fail, ads may stop until a payment succeeds. [M] The backup method is charged only when the primary is declined. [M] If the primary is declined, a prepayment can keep ads running while you resolve the decline. [M] After a declined bank account payment, ads may be delayed by up to 7 days while the payment is confirmed. [M]

Why it behaves this way: Google has already shown ads whose cost it has not collected, so it stops further spending until it can collect. [I]

Sources: F987, F988, F749, F986, F981, F699

#### Why a card is declined and the fix for each cause

The help pages list these causes and fixes for a declined credit card. If no reason is listed, contact the card company for more information. [M]

| Cause | Fix |
|---|---|
| Insufficient funds | Add funds, then retry the card. [M] |
| Credit limit or single-transaction limit exceeded | Ask the bank to raise the limit, then retry. [M] |
| Card number or CVV/CVN (the 3 or 4 digit security code) entered wrong | Re-enter the card information carefully. [M] |
| Bank blocks internet or international transactions | Have the bank authorize them and retry, or use a card that allows them. [M] |
| EU card needs Strong Customer Authentication and the bank does not support it | Use another payment method. [M] |
| Card exceeded the maximum number of charges it can receive in a period | Contact the bank; this is a bank-side limit. [M] |
| One-time use card number has expired or reached its limit | Generate a new card and enter its details. [M] |
| Card declined several times | Contact the bank first, then re-add the card or add a new one. [M] |

Worked example ([I]): a $400 prepayment is declined and the Billing Summary gives no reason. Step 1: call the card company and ask for the reason. Step 2: if the bank says it blocks international transactions, ask it to authorize them. Step 3: in Billing, open Settings, find the card under Payment methods and select Fix it to retry. Step 4: if the bank confirms no problem, remove and re-add the card or add a new one.

To retry a declined card: in the Billing menu go to Settings, find the card under Payment methods and select Fix it. [M] To change details: select Fix it, correct the information and select Save updates. [M] Contact your bank before re-enabling a declined method to confirm the card is fine and authorized for Google Ads. [M] Some PayPal and ASSIST errors have their own meaning: the ASSIST error "AUTHORIZATION DENIED. Timed out" means payment details were not entered within 15 minutes. [M]

Common mistake: retrying the same card repeatedly without asking the bank. Each retry meets the same bank rule, so the outcome does not change. [I]

Sources: F640, F641, F642, F643, F644, F645, F646, F647, F971, F709, F1000, F1002, F966, F628, F629, F649, F650, F1009, F1004

#### Fixing a declined bank account or direct debit

1. Open the Billing Summary to see the decline details. [M]
2. Pay the outstanding balance. Paying by credit card is the fastest way to get ads running again. [M]
3. Check that all bank account details are correct, and call the bank if needed. [M]
4. In Settings under Payment methods, select Fix it on the bank account. [M]
5. After re-enabling, the payment normally processes within 4 working days, and ads can run within 24 hours after processing. [M]
6. If re-enabling shows an error, pay by credit card or real-time bank transfer, or add a new bank account. [M]

After you pay off the balance, direct debit must be re-enabled if you want the bank account to stay primary. [M] To use a different bank account for this payment and future direct debits, change the primary payment method. [M] One way is to verify a test deposit in the new account, after which the outstanding balance is typically charged within about 5 working days. [M] Resolving the problem and clearing any overdue balance should normally reactivate ads paused for a payment issue. [M]

Sources: F964, F631, F633, F634, F635, F636, F637, F638, F639, F630, F632

#### Verification after a decline

Google may require payment verification, especially after a decline, and it may involve submitting documents. [M] For a billing or payment suspension appeal, you may be asked to verify your payment method within 30 days before the appeal is processed. [M] Only admin users of the account can complete the challenge that unpauses it. [M] Google recommends appealing only after the needed changes are made and the account is ready for re-review. [M] To run ads again on a reactivated account, you must update payment information and make a payment. [M]

Sources: F967, F960, F611, F961, F974

#### Chargebacks

A **chargeback** is a reversal of a card charge that your bank or card issuer performs after you dispute it. For fraudulent charges, contact your bank or card issuer to dispute them and request a chargeback. [M] If Google disagrees with a chargeback and the bank does not resolve it in your favor, the charge is not returned and the account stays active. [M] If Google disagrees but the bank rules in your favor, the account has an overdue balance and a payment is needed to keep ads running. [M]

Sources: F664, F586, F587

#### Mistakes to avoid
- Treating a decline as a Google Ads fault. The decision is the bank's. [M] [I]
- Having no backup card, or letting it expire. [M]
- Paying twice after a PayPal "No reason provided" error without checking whether the first payment arrived. [M]
- Sending proof of payment with unredacted bank or card numbers. [M]

Sources: F648, F982, F750, F809, F739

### 2.5 Invoices and statements

Google Ads produces money documents in two broad forms. Which one you get, and when, depends on your payment method and your billing country [M]. This section explains what each document is, where to find it, how to pay against it, how to correct or dispute it, and what changes when an agency or a manager account is involved.

Sources: F1063

#### The documents and what each one is

An [**invoice**](14-glossary.md#invoice) is a bill: a document that lists what you owe for a period and when it is due. A [**statement**](14-glossary.md#statement) is a summary of billing activity for a period; it records what happened but is not itself a request for payment. Google provides a monthly statement in countries that use statements [M]. In many countries a third document, the [**local tax invoice**](14-glossary.md#local-tax-invoice), is a bill in the format that the local tax authority requires, and it exists so the advertiser can do local accounting and tax reporting [I]. For eligible accounts the statement is usually generated first and the local tax invoice follows shortly after [M].

How the documents arrive differs by payment arrangement:

| Arrangement | What the help pages say you receive | Notes |
|---|---|---|
| [**Monthly invoicing**](14-glossary.md#monthly-invoicing) (costs build up first, then one invoice arrives) | One monthly invoice for your costs; you also get a line of credit [M] | The invoice is available as an electronic version in the account [M]. A commercial invoice and, depending on the country, a fiscal invoice, plus a payment receipt once a payment is matched to an invoice [M] |
| [**Prepay**](14-glossary.md#prepay) (you pay first, then ads spend the balance) | A prepayment invoice is generated each time you make a payment [M] | Taxes are charged at the time of the prepayment under local rules in many countries (see 2.6) [M] |
| Countries with statements | A monthly statement summarizing billing activity [M] | Statements and receipts are not mailed or emailed in most countries [M] |

Some further points about what goes onto these documents:

- Campaign costs and other advertising service charges are shown together on one simplified invoice [M].
- A campaign set to $0 USD is not billed and does not appear on invoices. Zero-cost sponsorship campaigns also do not appear on standard invoices [M].
- If a month has no click costs, either no invoice is generated or an empty invoice is generated [M].
- You cannot get a separate local tax invoice or statement for each campaign. In Google Ads, an invoice can be split only by account [M].
- If invalid clicks were billed before Google detected them, a credit appears on the next invoice where appropriate and possible [M].
- The language of invoices and statements is the document language you select; if none can be selected, the official language of the billing country is used [M].
- In most countries, Google does not mail or email local tax invoices, statements or payment receipts; you download them from the account [M].

Sources: F1059, F1156, F1070, F1111, F1083, F1178, F1166, F1167, F1105, F1077, F1213, F1141, F1149, F1165, F1181, F1069, F1277

#### Recognising a Google Ads charge on a bank statement

Charges on a bank or card statement appear as GOOGLE *ADS followed by a 10-digit Customer ID, which is the account where the charge originated [M]. Not every line on a card statement is a real charge: a payment authorization can appear on the statement, but it is not an actual charge and is removed automatically [M].

To investigate a real charge:

1. In Google Ads, open Billing, then the month card under Billing Summary and Payments. It gives the date, amount and transaction ID of the charge [M].
2. If you need to contact Google Ads support, have four things ready: the reason for the dispute, the date, the amount and the transaction ID [M].
3. If you cannot access the Google Ads account at all, use the Unidentified Google Ads Charges Troubleshooter instead [M].

Sources: F1015, F1062, F1016, F1017, F1018

#### Where to find invoices and statements, and when they appear

The main screen is the Invoices overview. Open it by signing in to Google Ads, selecting Billing, then Invoices overview [M]. To see the invoices of an account you sign in to its paying manager account (the manager account that pays for it) or any manager account above it [M]. For US customers paying in USD, invoices to pay are in Billing, then Documents, in the paying manager account [M]. Local tax invoices and statements are found by choosing Tax and statutory documents at the top bar of Documents [M]. The Transactions table defaults to the last 3 months of debits, credits and invoices, and its middle drop-down filters by type: all, costs, payments, adjustments, promotions or taxes [M].

On the Invoices overview the status cards use these definitions [M]:

| Card | Meaning |
|---|---|
| Due soon | Open invoices coming due within the next 20 days |
| At risk | Overdue invoices that must be paid to avoid suspension of services |

Invoices under dispute do not add to suspension risk while the dispute is in progress [M]. The overdue invoice total is also the figure to check if your account is suspended for non-payment: unpaid invoices are shown in the Invoice status column of the Invoices overview [M]. Filters applied in the filter panel change all the data on the page, so clear them if totals look wrong [M]. Saved custom filters are under the drop-down at the top of the invoices table [M]. Text search only finds text that actually appears on the invoice [M].

**When documents become available.** The help pages give several timings. They are all from Google's own pages, but the pages do not always say which countries or arrangements each timing belongs to, so treat the invoice itself and your account as the authority.

| Document | Timing stated |
|---|---|
| Monthly invoices and statements, general | Usually finalized between the 5th and 7th business day of the month [M] |
| Monthly statement | Available from the 5th business day of the following month [M]; another passage says statements are not generated until the 7th day of the following month [M] |
| Local tax invoice and statement | From the 5th business day of the following month [M]; for some accounts not until the 15th business day, and a payment receipt can be printed in the meantime [M] |
| Invoice for a month | From the 7th business day of the following month [M]; one passage names the business day without giving a count [M] |
| Monthly invoicing, emailed invoice | Within 5 business days of the start of each month [M]; the 5th business day with payment instructions [M]; within 7 days [M]; within 15 business days for the commercial invoice [M] |
| Monthly invoicing where a Nota Fiscal (Brazilian fiscal invoice) is issued | Commercial invoice and Nota Fiscal by email between the 5th and 10th of each month [M]; Boleto receipts are issued on the last day of the month and emailed to the account contact between the 5th and 10th business day of the next month [M] |

Statements and local tax invoices are not generated on weekends or bank holidays, so expect a delay around them [M]. The link for the current month does not appear until that month ends [M]. Until statements are ready, you can print a payment receipt from the Summary page or download last month's activity from the Billing Activity page [M].

**Downloading.** Statements and local tax invoices download as PDF files, and selected ones download automatically [M]. The help pages tell you in several places that your browser must not block pop-ups for the download to work [M]. One passage says the opposite, to set the browser to block pop-ups, so that page contradicts itself; the instruction that appears in more places is to allow pop-ups for the download [M].

Sources: F1024, F1180, F1050, F1074, F1086, F1244, F1026, F1027, F1028, F1162, F1163, F1161, F1031, F1188, F1187, F1025, F1064, F1103, F1072, F1089, F1108, F1097, F1098, F1102, F1087, F1081, F1155, F1104, F1100, F1092, F1060, F1065, F1116, F1066, F1115, F1088, F1067, F1114, F1071, F1107, F1117

#### How delivery is set up, and how to change it

- Monthly invoices are emailed only if the email address has been verified [M]. Invoice delivery email addresses on file must be verified [M].
- To receive invoices by email, add an address under Email invoice delivery. To receive them by email only, remove all mail invoice delivery addresses in the Payments account section [M]. The mailing address for documents is changed under Mail invoice delivery in the Google Payments account section of Billing Settings [M].
- By default, invoices show the registered business address [M]. Address or email changes must be made by the 25th of the month to take effect the following month [M].
- On the Billing Settings page of a consolidated billing account you can change invoice delivery options and the invoicing address [M].
- Notification preferences can be changed so that billing notifications arrive by email [M].
- Keep billing profile information accurate to avoid invoice delays and billing issues [M].
- Invoice format settings can only be changed for billing setups with Active status. The change is made with the pencil icon in the Invoice format settings column of the Billing setups table [M]. The invalid traffic credit setting should be updated before month end, before the invoice is generated [M]. If no pencil icon appears next to a detail, you cannot update that detail yourself [M].

Sources: F1082, F1126, F1085, F1084, F1119, F1124, F1125, F1179, F1182, F1159, F1052, F1054, F1053, F1055

#### Paying an invoice

Typical monthly invoicing payment terms are 30 days after the invoice is issued [M]. The exact due date is printed on each invoice [M].

**Online payment.** Online invoice payments in the Google Ads interface are available only to customers in the US paying in USD. UK (GBP) customers and customers in 19 eligible EU countries pay through the Google Payments Center (called Payments Centre on the UK page) instead [M]. Only invoices billed in certain currencies can be paid online [M]. Only Admin or Billing users of the paying manager account can add a bank account or make online invoice payments, and a bank account must be added to the payments profile first [M]. A payment can take up to 5 business days to be processed [M]. If the issuing bank blocks online or international transactions, the advertiser must ask the bank to allow them [M].

**Bank transfer or wire.** Always put your Google invoice number (not the local tax invoice number) and any credit memo numbers on the payment [M]. Without them the payment may be applied to your oldest outstanding charges [M]. Incoming payments are by default applied to the oldest open invoices first, a rule called [**FIFO**](14-glossary.md#fifo) (first in, first out) [M]. If the invoice numbers do not all fit in the bank's payment form, share the remittance information (the list of invoice numbers and amounts being paid) within 3 business days [M]. On the day you send a wire, email the address on your Google invoice or your Collections representative [M]. Remittance advice with invoice numbers and amounts is recommended, though not mandatory, alongside proof of payment [M]. If Google gets no response about an unapplied payment, it may apply the payment to your oldest open invoice [M]. An advance payment cannot be accepted before the invoice has been generated [M].

Worked example of FIFO [I]: you owe $500 USD from October and $700 USD from November and send $600 USD with no invoice numbers. The October invoice is closed ($500) and $100 USD goes against November, which may not be what you intended. Naming the November invoice on the payment avoids this [I].

**Payment not showing.** When contacting Google about a transfer that has not been reflected, attach valid proof of payment, such as an uncropped bank statement screenshot or a scanned receipt [M]. Monthly invoicing customers whose payment still does not show after the standard checks can contact the Google Ads collections team through a specific form [M]. For iDEAL payments, if the payment is not credited within 2 or 3 hours, the bank-to-GlobalCollect connection may have been interrupted [M].

**Available credit.** On monthly invoicing, available credit equals the credit line minus accumulated spend and unpaid invoices [M]. Example [I]: a credit line of $10,000 USD, $4,000 USD of accumulated spend and $3,000 USD in unpaid invoices leaves $3,000 USD available.

**Overdue invoices.** If a suspension is due to unpaid invoices, pay them right away to reactivate the account [M].

Sources: F1154, F1047, F1045, F1046, F1173, F1048, F1049, F1051, F1044, F1171, F1172, F1176, F1174, F1175, F1164, F1177, F1170, F1133, F1158, F1134, F1157, F1061, F1160

#### Credits, credit memos and unapplied adjustments

A [**credit memo**](14-glossary.md#credit-memo) is a document that reduces the balance due on an invoice [M]. To apply a credit memo to an open invoice, use the Get help with invoice payments form and give the credit memo number and the invoice number [M]. Options for unapplied adjustments such as credits:

1. Underpay your next invoice by the adjustment amount. Example from the help pages: with $53 USD of unapplied adjustments and a $200 USD open invoice, pay $147 USD to close the invoice [M].
2. Ask the collections team to apply the adjustment. Include the invoice numbers and the amount to apply to each [M]. The collections team is reached through the Get help with invoice payments, related suspensions and statement of account requests form [M].
3. Pay invoices in full or in part with credits through the Google Payments Center [M].

A credit transfer is requested through the collections agent, the collections team, or the Get help with invoice payments form, or by contacting Google [M]. Some Statement of account features may be hidden depending on the user's permissions [M].

Where negative invoices are not allowed, excess credits are kept in storage instead of being shown as a negative balance. During that period the invoice shows a zero balance and the stored credits are used automatically for ad spend in any later month [M].

Sources: F1029, F1030, F1128, F1129, F1130, F1131, F1132, F1022, F1023, F1057, F1058

#### Consolidated billing and agency payer changes

[**Consolidated billing**](14-glossary.md#consolidated-billing) lets a manager account combine all linked account invoices into one monthly invoice, so one invoice payment covers all accounts in the manager account [M]. All accounts on one consolidated invoice must be linked to the same paying manager account [M]. One consolidated invoice can cover up to 50,000 Google Ads accounts; customers with more need a second setup [M]. Invoices can be consolidated only if they were generated in the same month, and at least 2 invoices must be selected [M].

Rules for who pays (the "payer"):

- A [**Sequential Liability**](14-glossary.md#sequential-liability) contract (a contract in which an agency is liable for payment to Google only after the advertiser) requires 2 payments profiles on an account and its invoices [M]. To create a setup that is not Sequential Liability under a manager account (MCC) that has a Sequential Liability profile, create a new MCC and make it the Paying Manager [M].
- To change who pays for an existing account, sign in from the MCC that has the profiles linked to it [M]. Change who pays is greyed out if you are not logged in as an admin of the account's current paying manager; other reasons are also listed on the help page [M].
- Payment terms stay the same whether the advertiser or the agency is primary [M].
- Where an advertiser resides in Mexico and the ads show there, Google must invoice advertising costs directly to the end advertiser [M].

When a client account is transferred to a new agency [M]:

1. The intended transfer date, not the completion date, decides which agency is the responsible payer for an invoice.
2. After the transfer completes, eligible open invoices are automatically rebilled to the new agency, but only invoices dated after the transfer date.
3. Admins on the affected Payments Profiles and manager accounts get an email whenever an invoice is rebilled.
4. Open invoices that need rebilling but fail the automatic criteria must be handled by opening a dispute.
5. To stop rebilling, change the intended transfer date to today or a future date.

Bulk upload changes: BillingActionType=BillingSignup is the default for adding new invoice setups in a bulk upload [M]. Adding an account to an existing invoice setup requires that setup's 16-digit Payments Account ID [M]. Entering Now as the Requested Transfer Date applies the change as soon as the upload is approved [M].

Sources: F1203, F1204, F1150, F1151, F1152, F1153, F1214, F1215, F1035, F1034, F1036, F1202, F1201, F1021, F1020, F1038, F1039, F1040, F1041, F1042, F1043, F1184, F1186, F1185

#### Purchase order numbers

A purchase order (PO) number is the reference that a customer's own accounting system assigns to a purchase; printing it on the invoice lets the customer match the invoice to its internal records. PO numbers can also be added to an account on consolidated billing, where they appear on consolidated invoices and account statements [M].

To change a PO number on an invoice that already exists:

1. After you update the PO settings, regenerate the invoice with the Regenerate invoice with updated information button at the top of the invoice page [M]. The updated invoice appears in the account within 24 hours and keeps the original invoice number [M]. Invoice regeneration with an updated PO number is not available in some countries, including Mexico, Argentina, Brazil, Italy, Indonesia and India [M].
2. If the PO settings are not updated, later invoices keep using the old PO settings [M].
3. In Payments Center, open Statement of Account, select the invoices, and choose Dispute or change invoice from the Action menu to change a PO number on open invoices [M]. Payments Center allows invoices from only one product at a time [M]. You can apply one new PO number across all selected invoices, but not when only one invoice is selected [M]. You can also apply a new PO number to all invoices that use a selected budget [M]. Invoices eligible for automatic regeneration arrive by email within 24 hours [M].

Sources: F1189, F1127, F1191, F1192, F1190, F1193, F1194, F1195, F1196, F1197, F1198, F1210, F1211, F1212

#### Correcting an invoice and disputing it

Invoice disputes and change requests are made in the Google Payments Center, and before payment [M]. Only open invoices that are partly paid or have no payments or credits applied can be disputed [M]. An Admin can decide which other users may request invoice changes [M]. A file or photo can be uploaded with a change request, and after submission an email with a unique dispute ID is sent [M]. For Brazil, Argentina and Mexico, a dispute or change of an end-year invoice is processed only within 30 days; later requests are rejected [M]. Payor name or address can be disputed only by customers in France under a Loi Sapin setup [M]. Corrections to a Tax ID or tax rate must state the new value in the correct format and explain why the original is wrong [M].

Rules for particular corrections:

| Change | Rule |
|---|---|
| Bill-to name | Edit at least 14 days before the end of the month for it to appear on the next invoice [M] |
| Other invoice corrections | Fill in the correction note and send it to Google as an attachment; after Google's confirmation email the invoice can be used with the correction note [M] |
| Regeneration (general) | The updated invoice is available to download in about 24 hours and keeps the same invoice number [M] |
| Issued statement or local tax invoice | Cannot be changed, even if billing information was entered incorrectly [M] |
| Documents with errors other than VAT invoices | Correct your account information first and wait 24 hours before requesting new documents [M] |
| Invoice and credit memo balance questions | Use the Get help with invoice payments form [M] |

If a regional invoice has an error, the request goes through the same form; for country-specific document requests (Russia, Ukraine, China, Brazil) see 2.6.

Sources: F1217, F1206, F1205, F1218, F1216, F1207, F1208, F1209, F1427, F1428, F1079, F1080, F1249, F1075, F1076, F1068, F1090, F1109, F1265, F1030

#### Operating charge on the invoice

The operating charge is a surcharge that Google adds to certain accounts; the help pages say it is added once a month after the invoice is generated [M]. Its details appear on the commercial invoice and, at month end, on the Transactions page under Operating Charge [M]. For where the rate and the countries are set out, see 2.7.

Sources: F1032, F1033

#### Regional document details

| Country | What the help pages say |
|---|---|
| Argentina | Banelco legal receipts each carry a 4-digit control code that guarantees authenticity [M] |
| Taiwan | Credit line accounts get VAT on the monthly invoice and a GUI (a government uniform invoice) mailed with each invoice; the GUI arrives within 4 weeks of a payment [M] |
| New Zealand | From November 1, 2018, invoices are issued by Google New Zealand Limited as reseller [M] |
| Russia | The KPP (a tax registration code) can be changed only if the INN (the company tax number) stays the same [M] |
| Ukraine | Company name can be changed only if the EDRPOU stays the same [M] |
| South Korea | The LG U+ payment receipt cannot be used for VAT reporting [M]. Monthly invoicing customers who use KRW and give a valid Business Registration Number also receive a monthly local tax invoice from MakeBill [M] |
| Mexico | Postpay accounts with a valid RFC receive a monthly electronic invoice within 5 days of the following month [M] |
| Vietnam | From April 1, 2025, Google Vietnam Company Limited issues invoices as reseller for affected accounts; a valid Vietnam Tax Code is required for a valid tax invoice [M] |
| China | Fapiao quota limits: a Credit Adjustment line is the part of an amount moved to a separate invoice, and a Debit Memo line is the part moved from the original [M]. The local e-fapiao cannot currently be downloaded from the account [M]. Organization accounts can download e-Fapiao by logging into the China Government e-Tax system [M] and can download e-Fapiao issued from January 2025 onward in Google Ads or Google Payments Center [M] |
| Israel | Customers can receive monthly statements and payment receipts [M] |
| Russia and Ukraine (hard copies and reprints) | Duplicate hard copies can be requested for the usage VAT invoice, Act of Acceptance and advance VAT invoice; hard copies of the act of reconciliation and pro forma invoice can also be requested [M]. Reprints or resends of Act of Acceptance, Act of reconciliation, Terms and Conditions and Proforma invoice go through Documents, then Actions, then Reprint or Resend [M]; for Proforma invoices only Business and Individual entrepreneur customers can use this [M]. Generate the proforma invoice in the Google Ads account you want to pay for before paying, to get the correct bank details and reference number [M]. The electronic pro forma invoice downloads within 24 hours [M] |

Sources: F1138, F1139, F1140, F1142, F1143, F1146, F1144, F1093, F1145, F1147, F1148, F1094, F1095, F1101, F1256, F1096, F1099, F1078, F1113, F1120, F1121, F1122, F1118

### 2.6 Taxes

Advertising on Google is taxed under the rules of the country where you are billed, not the country where the ad is seen. This section explains what decides your tax treatment, how the tax is added to the money you pay, and then lists the country rules that the help pages publish. As of December 2026 these rates and rules change often, and the pages say the governments can change them, so check the live page for your country before relying on a figure here.

#### What decides the tax on your account

Taxes applied to an account depend on the country of the billing address and the account currency [M]. They also depend on the payment method and the payment setting [M]. The country and currency chosen when a new account is created determine its documents and taxes [M]. Three settings made when the payments profile is created carry weight:

- **Account type.** It defaults to Organization and can be changed to Individual if appropriate for tax purposes in your country [M]. Most profiles are Organization; the type affects taxes and verification [M]. For Organization account types, the billing country must match the business registration document [M].
- **Purpose of use and tax status** at sign-up affect how VAT is assessed and reported [M]. The Purpose of use setting is permanent [M]. It decides the tax treatment of the account [M].
- **Tax IDs** (VAT, GST or other registration numbers) change what is charged in many countries, as the table below shows. In some countries, such as Brazil and Ukraine, the tax ID cannot be edited [M], and tax IDs and the company name cannot be switched from one registered company to a different one [M].

After a change of payer, documents and taxes follow the new payer's details [M]. A change to tax status or VAT information does not affect past transactions; it takes effect only from the date Google makes the change [M]. Information such as the VAT ID cannot be changed retrospectively on an invoice, and Google cannot change the GSTIN (India's tax ID) on invoices that are already finalized [M]. Google does not use the actual payee's details to issue VAT invoices, because the transfer is treated as made by the account holder [M]. Google cannot advise on VAT, so questions about whether you must register go to a tax advisor or revenue authority [M].

Sources: F1236, F1237, F1227, F1424, F1425, F1233, F1325, F1326, F1395, F1234, F1371, F1232, F1370, F1248, F1112, F1364, F1266, F1389

#### How the tax is added and what you enter into campaigns

**VAT** (value added tax) and **GST** (goods and services tax) are consumption taxes added to the price of a service, usually as a percentage of it. Bids and budgets you enter in campaigns do not include VAT [M]. VAT on Google Ads charges is calculated on usage, meaning the value of accrued clicks and impressions [M]. When the tax is charged depends on the country:

- Monthly: in North America, transaction taxes on applicable Ads services are charged at the end of every month, on top of local municipal taxes based on the billing address [M]. In Russia, VAT may be charged once at month end on costs accrued that month [M].
- At payment: in some countries taxes are charged at the time of a prepayment under local rules [M]. Where VAT is deducted from Google Ads payments in your country, include that VAT when making your payment [M], because Google deducts it from the amount you pay and credits the remainder [M].
- At spend: in Ukraine VAT may be charged once a payment is fully spent in the account, or at month end when a payment is only partly spent [M].
- Credits: VAT is applied automatically to usage paid from a promotional or adjustment credit, and is refunded once that credit is spent [M]. In Ukraine, VAT on promotional or adjustment credit is applied first to the costs paid by that credit [M].
- Surcharges: applicable sales tax, VAT, GST or QST is charged on top of the new regional surcharges [M], and applicable taxes such as VAT also apply to the operating charge [M].

Worked examples of VAT deducted from a prepayment. If the payment includes tax, credited amount = payment divided by (1 + tax rate). Taiwan example from the help pages: a NTD 1,050 payment is assumed to include 5% VAT on top of the credited amount, so NTD 1,000 is credited and NTD 50 goes to the tax authority [M]; check [I]: 1,050 / 1.05 = 1,000. China: a 1,000 CNY prepayment at 6% VAT credits 943.40 CNY after 56.60 CNY VAT is deducted [M]; check [I]: 1,000 / 1.06 = 943.40. Mexico: on a MXN 116 prepayment, MXN 100 is credited and MXN 16 goes to tax [M], which implies a 16% rate [I]. South Korea with LG U+ prepayment: Google deducts 10% VAT from the payment before serving ads [M]. Operating charge example: a 100% operating charge on $10 of out-of-Argentina spend brings the August total to $110 before taxes [M].

If no VAT was charged on Google Ads costs, the advertiser may have to self-assess VAT (calculate and pay it to its own tax authority) and should ask the local tax office [M].

Sources: F1375, F1264, F1372, F1346, F1373, F1277, F1406, F1396, F1235, F1246, F1385, F1386, F1374, F1387, F1429, F1228, F1313, F1314, F1315, F1319, F1382, F1381, F1226, F1278

#### European accounts

| Situation | Rule |
|---|---|
| EU business address outside Ireland | VAT is not charged to the account; the advertiser must self-assess and pay VAT at the local rate of its EU Member State [M] |
| Irish business address | VAT at the current Irish rate, which the Irish government can change [M] |
| Ireland-served accounts | No VAT charged unless Eligible non-business was selected at signup [M]. VAT 13b/56b exempt advertisers must tick the box under "Do you have a VAT ID" [M] |
| Irish VAT ID change | Billing, Settings, Ireland tax info, Manage tax info, Add tax info, then enter the VAT registration number [M] |
| Personal and unregistered Individual entrepreneur customers served by Google Ireland and paying by credit card | 20% VAT from January 1, 2022 [M] |
| France (served by Google France SARL) | VAT at French standard rates, which can change [M]. Google needs the VAT, SIRET or SIREN number depending on tax status [M]. Mandatory French e-invoicing rules may apply [M]. Add or change SIREN/SIRET or VAT ID with the France tax information form [M] |
| Estonia | VAT rose from 20% to 22% from January 1, 2024; Estonian business accounts self-assess at the member state's current rate [M] |
| Luxembourg | VAT rose from 16% to 17% from January 1, 2024 [M] |
| Spain | Spanish Indirect Tax rate is 7% for Las Palmas and Santa Cruz de Tenerife and 0.5% for Ceuta and Melilla (dated May 1, 2022) [M] |
| Italy | Habitual exporters must submit their Declaration of Intent (DOI) electronically to the Italian tax authorities to get the VAT exemption [M] |
| San Marino and Vatican City | Organizations with billing addresses there are exempt from VAT; local tax e-Invoices are generated only after a VAT ID or tax ID is added to the Payments profile [M] |
| Turkey (served by Google Turkey) | VAT at the Turkish standard rate, which the government can change [M]. A 100% exemption requires submitting an exemption certificate through the form [M] |

A VAT registration number starts with a country-specific ID and has a maximum of 12 characters; it is different from the tax number, so enter the VAT registration number [M]. A VAT invoice for a month is available from the 5th business day of the following month, and is not generated on weekends or bank holidays [M].

Sources: F1238, F1250, F1251, F1330, F1239, F1334, F1391, F1335, F1336, F1383, F1388, F1390, F1254, F1255, F1392, F1393, F1394, F1327, F1341, F1342, F1343, F1309, F1310, F1311, F1328, F1329, F1331, F1332

#### Eastern Europe, Russia and Central Asia

| Country | Rule |
|---|---|
| Russia | 20% VAT on every payment, with no exceptions [M]; VAT applies at the current Russian rate whichever tax status is chosen, charged on actual usage [M]; advertisers on USN (a simplified tax regime) still pay VAT because Google Russia operates under the general tax regime [M] |
| Ukraine | Google Ukraine operates under the general tax regime, so advertisers also pay VAT [M]. Applicable taxes are deducted from a money transfer prepayment [M]. When VAT registration status changes, earlier accounting documents cannot be revised [M] |
| Tajikistan | 14% VAT for individuals and individual entrepreneurs [M]. Not applied to electronic services for a Business-status entity [M]; if Business status is not confirmed, 14% is charged [M] |
| Kyrgyzstan | 12% VAT on electronic services from October 1, 2024 [M] |

Russia and Ukraine documents: the electronic usage VAT invoice and Act of Acceptance for the previous month can be downloaded from the 3rd to the 7th of the month, and a duplicate can be requested only from the 20th of the current month [M]. The two share the same document number and costs, and they are always revised together [M]. The electronic advance VAT invoice is available within 48 hours after Google receives the payment, and a duplicate can be requested only 10 business days after the payment appeared in the account [M]. A usage VAT invoice duplicate is reprinted from the Transactions page using the drop-down next to its name [M]. VAT invoices and Acts of Acceptance are sent automatically to legal entities each month [M]. VAT invoices are mailed automatically after each payment to VAT-registered legal entities and individual entrepreneurs [M].

Sources: F1243, F1367, F1368, F1369, F1240, F1422, F1384, F1399, F1400, F1401, F1402, F1257, F1258, F1259, F1263, F1260, F1261, F1262, F1421, F1423

#### Americas

| Country or region | Rule |
|---|---|
| Argentina | 21% VAT on all payments for invoicing accounts [M]. Google Argentina collects GRT perception taxes in 9 provinces [M]. Tax documents (F.460/J, CM01/CM02, CM05) decide which rates apply; if updated documents are missing Google must charge the highest rates, which can raise total costs [M]. Upload tax exemption certificates at sign-up so they are considered [M]. Banelco or PagoMisCuentas.com sign-ups require tax documents for both VAT and GRT [M]. A 3% VAT perception on prepay payments applies only to VAT-registered advertisers that are not VAT Withholding Agents and have no exclusion certificate [M]. Invoice type: a valid CUIT for a VAT-registered company gives type A, a DNI gives type B, and VAT-exempt VAT-registered companies may get type B [M]. The legal invoice is issued between the 3rd and 5th of each month for the previous calendar month [M]. Accounts created with a CUIT as a business cannot edit the business address because it is tied to the tax ID [M] |
| Brazil | Advertisers must add a CPF (individual) or CNPJ (company) tax ID when creating a payments profile [M]. If tax ID verification fails, re-enter the CPF and date of birth under Payer details even if already filled in, then Verify and Save; if it still fails, contact Google Ads support [M]. From January 1, 2026, CBS and IBS taxes are introduced on invoices and Nota Fiscals, and during the 2026 pilot they are shown for reference only [M]. From January 1, 2027, IBS and CBS (CIBS) taxes are also deducted from prepaid amounts [M] |
| Colombia | Provide tax information so Google can determine VAT [M]: select Yes if registered under Regimen comun, upload the RUT document as PDF and enter the NIT [M]. From January 2024 Google pays a 3% income tax on gross sales to Colombian customers with no withholding applied; invoices issued from January 2024 should not have withholding taxes and must be paid in full [M] |
| Chile | Provide tax information (VAT taxpayer yes/no; exempt from the additional tax yes/no) [M]. From September 2020, without it a 19% VAT is added to invoices [M] |
| Peru | 18% VAT on digital services for individual customers from February 2025 [M]. VAT registration status is set automatically from account type and can be corrected in the payments profile [M] |
| Mexico | Postpay accounts with a valid RFC get a monthly electronic invoice within 5 days of the following month [M] |
| United States | From January 1, 2026, Google collects Washington sales tax on digital advertising purchases [M]. Advertisers who claim business income from Google Ads must give Google's TIN when filing taxes [M] |
| Canada | GST/HST is charged unless a GST/HST registration number is added to the payments profile; monthly invoicing customers contact support with the number [M] |

Sources: F1288, F1289, F1291, F1292, F1293, F1290, F1287, F1294, F1295, F1296, F1297, F1298, F1267, F1229, F1230, F1231, F1419, F1420, F1276, F1299, F1300, F1301, F1302, F1303, F1304, F1305, F1306, F1307, F1308, F1413, F1414, F1145, F1344, F1345, F1346, F1347, F1348

#### Asia-Pacific

| Country | Rule |
|---|---|
| Australia | 10% GST [M] |
| New Zealand | 15% GST [M] |
| Singapore | 9% GST from January 1, 2024, up from 8% [M] |
| Malaysia | 8% sales and services tax from March 1, 2024, up from 6% [M] |
| Japan | 10% Japan Consumption Tax, invoiced by Google Japan G.K. [M] |
| South Korea | 10% VAT paid to the Korean tax authority [M]. From July 1, 2019 Google adds 10% VAT except for corporate advertisers with a valid Business Registration number [M]. Agreements with Google Korea LLC: 10% VAT on all transactions [M]. Corporate advertisers with a valid number get a monthly electronic VAT invoice within 10 days of the following month; individuals do not get one [M] |
| China | Google Advertising (Shanghai) charges VAT on all advertising services and issues only VAT Fapiaos [M]. Under the Shanghai VAT pilot, 6% VAT applies to all clients, including those outside Shanghai [M]. The scanned tax registration certificate for a Special VAT Fapiao must be PNG, GIF, JPEG or TIFF and no larger than 5 MB, and the name, tax ID and address must exactly match it [M]. Opting out of VAT Fapiaos in the Payments profile stops delivery until changed, but 6% VAT is still charged and reported [M] |
| India | Advertisers billed by Google Asia Pacific can avoid 18% GST by providing a valid GSTIN [M]. The Google location providing the service and the purchase location decide which GST applies [M]. A GSTIN and billing address mismatch notice can usually be ignored if the payments profile matches the GST certificate and documents are accurate [M]. TDS (tax deducted at source) on payments to Google India is currently 2% excluding GST and can change [M] |
| Indonesia | 11% VAT, invoiced by PT Google Indonesia [M]. Customers who withhold 2% tax must send a withholding tax slip so no balance stays outstanding: prepay and postpay customers email it with the subject "PTGI Withholding Tax Slip", and invoicing customers use the Google Tax Operations form [M]. VAT collectors must provide a Notice of Registration (SKT) [M]. From January 2025 the NPWP tax number has 16 digits and Google adds a leading 0 to existing 15-digit NPWPs [M] |
| Vietnam | 10% VAT, reduced to 8% until December 31, 2026, subject to change by the tax authority [M]. Valid Vietnam Tax Code needed for a valid tax invoice [M] |
| Philippines | 12% VAT from June 1, 2025: individuals not engaged in business always; individuals in business and corporate advertisers unless they provide a valid TIN [M] |
| Thailand | From September 1, 2021, 7% VAT without a 13-digit Thai VAT ID on the payments profile [M] |
| Bangladesh | From June 1, 2021, 15% VAT without a 13-digit BIN on the payments profile [M] |
| Cambodia | From October 1, 2022, 10% VAT unless a valid VAT TIN is provided; a provided TIN appears on future invoices [M] |
| Laos | From August 1, 2024, 10% VAT for business addresses in Laos [M] |
| Nepal | Organization accounts tick the declaration checkbox and enter their Nepal PAN [M] |
| Pakistan | 5% tax on offshore digital service fees paid on or after July 1, 2018, under the Pakistan Finance Act, 2018 [M] |
| Contract with Google Asia Pacific Pte. Ltd. | No local taxes apply to Google Ads activity and none appear on invoices [M] |

Sources: F1360, F1352, F1350, F1333, F1361, F1376, F1377, F1378, F1379, F1380, F1317, F1318, F1320, F1321, F1322, F1323, F1324, F1362, F1363, F1365, F1366, F1353, F1354, F1355, F1356, F1357, F1358, F1407, F1148, F1408, F1409, F1410, F1351, F1349, F1285, F1286, F1411, F1412, F1359, F1279

#### Middle East and Africa

| Country | Rule |
|---|---|
| Egypt | From July 1, 2024, 14% VAT for business-address accounts unless a valid TRN and UIN are provided; enter them in the Egypt tax info section and Save [M] |
| South Africa | VAT at the South African rate, which the government can change [M] |
| Uganda | 18% VAT from September 1, 2024. Individual accounts are charged and need no action; Organization accounts are charged unless they provide a valid Uganda TIN [M] |
| Zambia | 16% VAT on digital services from February 2025; VAT-registered customers should give their TPIN so invoices show it [M] |
| Zimbabwe | 15% VAT from May 1, 2024; monthly-invoiced VAT-registered customers can give their VAT Identification Number [M] |
| Kenya | Customers must give their Tax ID (PIN number) to avoid invoice validity problems [M] |
| Cameroon | 19.25% VAT for business addresses [M] |
| Côte d'Ivoire | 18% VAT from February 2025; VAT-registered customers should give their TIN [M] |
| Senegal | 18% VAT from June 2025; VAT-registered customers should give their NINEA [M] |

Sources: F1283, F1284, F1337, F1280, F1281, F1282, F1397, F1398, F1403, F1404, F1405, F1340, F1415, F1416, F1417, F1418

#### Previously: the India regulatory surcharge

A 2% India Regulatory Operating Cost applied to ads served in India when the billing country was not India, starting October 1, 2021; the help pages record that this was replaced by no charge from September 2024 [M]. Other country surcharges (for France, Spain, Austria and the United Kingdom) are covered in 2.7; they are added to your next invoice or statement and appear as separate line items [M].

Sources: F1223, F1224

#### Verifying business details and tax identity

For Business Registration, Google automatically tries to match the legal name and address against public registries such as Dun & Bradstreet; the check passes instantly when a registry match is confirmed [M]. If it does not match, organization verification documents are accepted: a state-issued registration or incorporation certificate, the most recent SEC filing (Form 10-K, 10-Q or 8-K), a business credit report from Experian, Equifax or TransUnion, an IRS letter confirming the EIN (such as CP 575), a copy of IRS Form 8871, 8872 or 990, or a dated letter on official agency letterhead for government or public agencies [M]. After a significant business detail change, Google's operations team reviews the updated details within 24 to 48 hours [M]. A successful DBA ("doing business as" name) review automatically approves the parent Business Registration check, while an insufficient document leaves the status Failed or Pending [M]. Some local-service categories list their own registration checks: carpenters must pass a business check and a business representative check, auto care and beauty categories list a business representative check for select users, and piercing studios list a business check for select users [M].

Sources: F1269, F1270, F1271, F1135, F1272, F1273, F1274, F1275

### 2.7 Surcharges and regional billing

Google Ads bills in one currency per account, under rules that depend on the country of the business. This section covers three things: the extra charges some countries add to advertising costs, the way country and currency limit which payment options you get, and a set of country-specific billing rules.

#### Country and currency decide what you can use
A **billing country** is the country of the business address on the [**payments profile**](14-glossary.md#payments-profile) (the record that holds who pays, the address and the payment methods). The billing country you select determines which billing options and which currency are available [M]. At sign-up, the country, the currency and the payment method together decide which payment settings you are offered [M]. The same dependence holds later: the payment settings available to an account follow its billing country and currency [M]. A method that is normally available for a country and currency can also become unavailable for one account for a while, and the review that makes a method available can take longer than usual [M].

Why this matters: the currency of an existing Google Ads account cannot be changed [M]. So the currency you pick at sign-up locks in which payment methods you can ever use on that account, and the only way to change currency is a new account.

Some methods carry hard requirements. Requirements the help pages state:

| Payment method | Requirement |
|---|---|
| iDEAL bank transfer or money transfer | Account currency is the Euro; business address in the Netherlands; a bank in the iDEAL network [M] |
| BPAY | Business address in Australia; Australian Dollar (AUD) as account currency [M] |
| Boleto bancário | Business address in Brazil; Brazilian Real as account currency [M] |
| Money transfer in Japan, and convenience store and Pay Easy payments in Japan | Business address in Japan; Japanese Yen (JPY) as account currency [M] |
| NetBanking (India) | Account currency is the Indian Rupee (INR) [M] |

Two further currency rules: when you change to a card for a Belarus billing country, the account currency cannot be changed [M]; and Chinese Yuan advertisers paying with a China UnionPay card must re-verify the card, following a People's Bank of China mandate [M]. Money transfers may also have a minimum amount that depends on location and currency [M]. Payment thresholds (the amount at which an account is charged) differ by account, country and currency, so the help pages tell you to read your own account for the current threshold [M].

Common mistake: choosing a currency for convenience at sign-up, then finding the payment method you need requires another currency.

#### Currency in multi-account setups
A **manager account** is an account that controls several client accounts. Select a permanent currency for the manager account; client accounts are billed in their own chosen currencies [M]. Client accounts in a different currency from the manager account can be shown with currency conversion [M]. For consolidated billing (several accounts on one invoice setup), all the accounts must share one currency [M]. If they have different currencies you get one invoice per currency [M]. Open invoices can be grouped by currency and issue month [M]. Currency also limits what you can group: several invoices can go into one dispute request only if they share the same product and currency [M], and a currency value in a bulk upload must match the account's currency [M].

#### Monthly invoicing eligibility
[**Monthly invoicing**](14-glossary.md#monthly-invoicing) is a credit line: Google bills you after the month and you pay the invoice by check, bank transfer or another method, depending on location [M]. The help pages require spending at least $5,000 USD per month in any 3 of the last 12 months [M]. Worked example [I]: months with $6,000, $2,000, $5,500, $1,000 and $5,000 in spend give three months at or above $5,000, which meets the test; the other months do not matter.

#### Operating charges on out-of-country delivery: Argentina and Nigeria
An **operating charge** is an extra amount Google adds when an account billed in a local currency serves ads to users outside that country. It is not part of the budget you set.

**Argentina (Argentinian pesos, ARS).** From August 1, 2023, accounts paying in ARS are subject to operating charges when ads are served outside Argentina [M]. The charge applies only to spend from impressions or clicks by users located outside Argentina [M]. The rate can change each month with Argentine market conditions [M]. Published rates: 20% for 12/2023 and 01/2024, 10% for 01/2025 and 1% for 01/2026 [M].

**Nigeria (Naira, NGN).** From 1 January 2024, accounts paying in NGN face operating charges when ads are served to users outside Nigeria [M]. The rate was 50% for January 2024 and 1% for January 2025 and January 2026 [M]. Google may change the rate with Nigerian market conditions, calculates it every month and publishes it on the page when available [M]. The charge is added once at the end of each month, after the invoice is generated [M].

How the charge reaches your bill:
1. Your campaigns spend within the [**account budget**](14-glossary.md#account-budget) (the spending cap set for the account).
2. Spend that came from users outside the country accrues an operating charge at that month's rate.
3. The charge is added on top of the budget, not inside it [M]. Argentina's example: with a $100 account budget and $90 of operating charges, the bill is $190 plus taxes [M]. Nigeria's example: with a ₦100 budget and ₦60 of charges accrued, the account is billed ₦160 [M].
4. For prepayment accounts (you pay in advance and ads draw down the balance), the Argentine charge can be added after the prepayment is spent, leaving an open balance that is deducted from the next prepayment [M].

Worked example [I]: at the 1% rate for 01/2026, an Argentine account whose ads reached users abroad for 2,000,000 ARS of spend accrues 20,000 ARS of operating charge, on top of the budget.

Operating charges caused by legitimate clicks and impressions served according to your targeting are not refunded or credited [M].

Way out: businesses not domiciled in these countries that do not want to pay in ARS or NGN should move their campaigns to a new account in another currency, because the currency of an existing account cannot be changed [M]. A new account in a different currency is billed from a different Google entity and does not receive Argentina local documents [M].

#### The Brazil Local Ads Adjustment (from January 1, 2027)
As of December 2026 this is announced, not yet in effect. From January 1, 2027, a 2.9% Local Ads Adjustment applies on top of advertising costs for accounts billed in Brazil [M]. It applies when the account is billed in Brazil through Google Brazil in Brazilian Real (BRL), regardless of where ads are served [M]. Campaign location exclusions and distance reports do not prevent it [M]. Other platforms and services are not affected [M].

Where it appears:
| Account type | How the adjustment is charged and shown |
|---|---|
| Postpaid (you pay after spending) | Applied once at the end of each month, shown as a separate FATURA line on the billing statement, paid with the next charge [M] |
| Prepaid | Deducted from the available balance [M] |
| YouTube reservation placements | Applied once a month on top of placement costs [M] |

It is not a separate line on the Nota Fiscal (the Brazilian tax invoice) [M]. You can find it in the Transactions section of the account [M]. Official example: a R$100 budget plus R$2.90 accrued adjustment is billed as R$102.90 [M]. For prepaid accounts, deposits should cover the adjustment and applicable CIBS taxes if you want the whole balance to go to ad delivery [M]. Worked example [I]: to have R$1,000 of ads delivered you need a deposit of about R$1,029 (1,000 × 1.029), before CIBS taxes, whose rate the pages in hand do not give.

#### Regulatory operating costs (surcharges) by jurisdiction
Some jurisdictions add a **surcharge** (a regulatory operating cost) to ads served there. Surcharges are charged by the number of impressions or clicks served in each jurisdiction [M]. If you advertise in several, you pay only for those where ads actually served [M]. If ads are served in an unintended jurisdiction, exclude it from your targeting [M]. Surcharges also appear in the Transactions section [M]. Google does not refund surcharges caused by legitimate clicks and impressions served according to your targeting [M].

Changes the help pages record:
| Jurisdiction | Change |
|---|---|
| France | Was 2%; rises to 3% on 1 Jan 2027 (the 3% is not yet in effect as of December 2026) [M] |
| Spain | Was 2% before 1 July 2024; 3% from that date [M] |
| Italy | Was 2.5% before 1 January 2027 [M] |
| Turkey | From 1 January 2027, reduced from 4.5% to 2.25% [M] |
| India | From 1 September 2024, ads served in India no longer carry the 2% cost [M] |

Worked example [I]: 10,000 EUR of spend served in France after 1 Jan 2027 adds 3% = 300 EUR, charged only on impressions or clicks actually served there. The pages in hand do not give the new Italian rate.

#### Country-specific tax and invoice rules
- Spain: from 1 May 2022, Google charges an Indirect Tax to Individual account customers in the listed Spanish territories [M].
- Ukraine: advertisers paying by bank transfer with a Ukraine billing address pay 20% VAT at the current Ukrainian rate [M].
- Cameroon: tax invoices are generated at month end, with 19.25% tax applied to that month's activity [M].
- Estonia: local tax invoices download automatically as PDF files [M].
- China: local tax invoices for Individual account types cannot be downloaded from Google Ads or the China e-Tax system [M]. They are not generated on weekends or bank holidays, so can be late [M]. The download link for the current month does not appear until the month ends [M]. An act of reconciliation (a mutual-settlement document) covers a period starting January 1 and lasting no longer than one year [M]. Keep the Payer details in Billing Settings up to date, since accounting documents are generated from them [M]. China and Taiwan advertisers no longer receive credit memos for invalid activity, overdelivery or promo code credits [M].
- Vietnam: invoicing customers are recommended to accept a new Master Service Agreement for VND sign-ups [M]. Which billing setups appear in the list is limited to active setups with a matching currency that are not hidden in the paying manager account [M].

Sources: F1436–F1457, F1465–F1467, F1470–F1476, F1479–F1484, F1489–F1502, F1503–F1511, F1512, F1508–F1510, F1519, F1524, F1526, F1527, F1528, F1531, F1532, F1535–F1544, F1628, F1617, F1738

### 2.8 Refunds

A refund returns money you paid Google. Google Ads has several different situations that people call refunds, and each follows different rules: refunds of unused prepaid money while the account is active, refunds when an account is cancelled, credits for invalid clicks, and refunds when the payer changes. This sub-section separates them.

#### Which money can come back
- **Money you prepaid and did not spend.** A positive balance, such as a prepayment or a Google credit adjustment, is what an active-account refund needs [M].
- **Promotional credits cannot be refunded** [M]. Refunds are not issued when the money left in the account came from a promotional code [M]. A courtesy credit can be used only for future advertising and cannot be refunded [M].
- **Surcharges and operating charges** caused by legitimate clicks and impressions are not refunded (see 2.7) [M].
- **Outstanding balance:** refunds are not issued while you still owe a balance [M].
- **Verification prepayment:** a small prepayment may be requested at sign-up for verification [M]. It funds future advertising and is fully refundable on request or when the account is closed [M].
- **Payer change:** a positive balance is refunded when the payer changes, and refund status is on the Billing Transfer page [M]. Promotional credit is not moved to the new payments profile and is not refunded [M].

#### Refund while the account stays active
Who and what qualifies:
- Only users with Admin or Payments user permission on the payments profile can request it [M].
- It is available only if you paid by credit card or bank transfer [M]. Active-account bank transfer refunds are limited to United States customers [M].
- Accounts in Argentina, Brazil, China, India, Mexico, Russia, South Korea, Taiwan and Ukraine cannot get active-account refunds [M].
- Eligibility can also depend on account health and standard security reviews [M].
- If the Request refund option is missing despite correct permissions, you have no balance currently eligible [M]. If you meet the criteria but still do not see the option, contact Support for manual review [M].
- Prepay money-transfer payments need 7 days to finalize before a refund can be requested [M].

Steps:
1. Open the Billing Summary and select Request a refund in the current month section [M].
2. Submit. Google processes it to your chosen payment method and emails status updates [M].
3. Follow status at the top of the Billing Summary page: Requested, Approved or Sent [M].

A refund request made from the Billing Summary page cannot be cancelled [M]. The refund can be lower than your total credit, because campaign charges incurred while it is processing are deducted [M]. A refund can be held until your identity is verified, and once verification succeeds the held refund is released immediately [M]. If active-account refund is not available, cancelling the account is the only way to get the remaining balance back [M].

#### Refund when the account is cancelled
Only admin users can cancel a Google Ads account to request a refund [M]. A suspended account holder who qualifies for a refund can cancel the account and receive it [M]. Unused account funds, excluding promotional credits, are refunded automatically after cancelling [M]. Remaining credit on a cancelled account is refunded automatically [M]. Refunds go back to the original payment method [M].

Problems and fixes:
- If the original card is closed, you may need to reactivate the account temporarily, add a new payment method, then cancel again to restart the refund [M].
- If bank details were not given at cancellation, they must be supplied before the refund can be processed [M]. If no refund started at cancellation, a Complete your refund option may appear for the bank refund form [M].
- Bank transfer payments through Banelco or PagoMisCuentas.com, money transfer payments, and payments by bank transfer, bank deposit or cash at Oxxo or 7Eleven require bank details [M]. Customers in South Korea, Taiwan, Argentina and Mexico must fill out extra forms in the account [M].
- A cancelled account's refund request can be cancelled by reactivating the account, if Google has not yet sent a confirmation email [M].
- Crimea: no refunds are processed after 1 February 2015, because U.S. law requires it [M]. Separately, affected account owners with unused prepayment balances may get refunds, to the extent legally allowed [M].
- Advertisers who used Giropay: refunds after cancellation are not affected (dated 2024-06-28) [M].

#### How long a refund takes
The help pages give different figures in different places and versions, so treat them as ranges:
| Case | Stated timing |
|---|---|
| Google's processing, active account or cancellation | About 2 weeks, plus up to 10 business days for the bank or card company [M] |
| Cancellation refund, overall | Generally 4–12 weeks including bank time; about 4 weeks for local payment forms in the listed countries [M] |
| Refund needing bank details | About 4 to 6 weeks [M] |
| When to contact Google | After more than 6 weeks in one place [M]; one page version says 60 days, another says 4 weeks [M] |
| Upper limit in one page version | Up to 60 days for Google to process [M] |
| Older page version, certain bank transfers | About 4 weeks [M] |

If the refund is still missing after those steps, contact your bank with Google's transaction reference number [M]. Google also reports payment disruptions at present, so refunds may be delayed (as of December 2026) [M].

#### Credits for invalid activity
**Invalid traffic** (invalid clicks and impressions) is activity from robots, automated tools or similar sources. It is not charged to the advertiser [M]. Invalid clicks Google does not detect immediately may be credited later [M]. The Invalid traffic card on the Overview page shows protection metrics and credits for past invalid activity [M]. Reports can show more conversions than clicks when a click is later found invalid and removed while the valid conversion stays [M].

On invoices, an invalid-activity adjustment shows the original invoice number, month of service, PO number, account budget name and campaign name [M]. After a rebill, the PO and invoice numbers on a credit are those from before the rebill [M]. Display settings: new billing setups show invalid activity credit line items per campaign by default, so each needs its format set [M]. The default for late invalid traffic credits shows IVT credit details as Off [M]. The No invalid activity details option hides them [M]. The default invoice format for a payments profile is chosen in the Invalid activity credits section [M].

Billed cost is the actual amount owed after adjustments such as overdelivery and invalid activity [M]. Differences between cost and billed cost come from service adjustments such as invalid click credits, overdelivery credits and credit adjustments [M]. Billing activity data can only be viewed for the past 3 months in that report [M]. A Personal tax status account receives one accounting document, a cash receipt, after each completed payment or refund [M].

Common mistake: expecting a promotional credit or leftover credit from a promotion to come back on cancellation. It does not.

Sources: F1556, F1558–F1563, F1568–F1613, F1614, F1617, F1619, F1634–F1637, F1639, F1641–F1650, F1663, F1675–F1677, F1702–F1709

### 2.9 Promotional offers

A **promotional offer** is money Google gives an advertiser to spend on ads, usually after the advertiser spends a set amount. The money is called promotional credit. This section covers how to receive, redeem and keep it, and what voids it.

#### How offers reach you
- Offers are sent selectively by marketing communications or shown on the Promotions page for existing advertisers. They are not available by request [M]. Google Ads promotions are offered occasionally by Google and partners and are applied automatically, and support cannot add them [M].
- Coded promotions need a code to claim; codeless promotions apply directly in the account [M].
- A promotional offer cannot be entered at manager account level [M].

#### How to redeem
1. Enter billing details in the account first; credit cannot be used without them [M].
2. During billing setup, pick the incentive offer dropdown (or type the code in the Introductory offer field) and select Apply [M].
3. Do it on time: most offers must be applied at sign-up, others within 14 days after the account is first created [M]. Expired offers cannot be accepted, replaced, reactivated or modified, and offers cannot be provided retroactively [M].

Only spending made after redeeming counts toward the offer [M]. Advertisers normally have 60 days to spend earned credit after it is added [M].

#### How credit behaves
- It can be used only for advertising costs [M].
- It adds funding on top of the account budget without reducing it [M]. Unused credit carries over to the next budget that is activated [M]. With monthly invoicing, unused credit rolls over to the next month until spent [M].
- Worked example [I]: with a $500 monthly budget and $200 credit, the $200 absorbs the first $200 of cost, and the budget still allows $500 of delivery; the account is billed for what exceeds the credit.
- If all costs in a reported period were covered by credit, the statement can show a zero-sum Act of Acceptance; costs reappear once the credit is used up [M].
- Unused credit is not refunded if the account is cancelled or the credit expires [M].

#### What cancels or voids it
- A billing transfer: active credits are not transferred or refunded when a billing transfer such as a change of account ownership starts, and they expire when it completes [M].
- Changing the billing country invalidates all promotions and promotional credits under the Terms & Conditions [M].

#### Misuse
Unacceptable uses include opening a new account only to use a credit shown on the Google Ads homepage, and using more than one promotional credit per customer [M]. Trying to sell promotional codes, or using more than one code on an account, can get the account suspended [M]. Creating several Google Ads accounts for one website and applying a code to each also violates the rules [M].

For partners: Google may suspend a Partners account's ability to receive new offers if it finds violations of policy or Partners terms, such as applying more than one offer to one account [M]. If the problem is not corrected in the time given, access can be suspended; repeated or serious violations can lead to immediate suspension without notice [M]. While suspended, no new offers can be applied to eligible accounts or passed to prospective clients from the Partners account [M].

Common mistake: assuming an offer can be added afterwards when the sign-up window has passed.

Sources: F1652, F1654–F1661, F1663, F1665–F1674, F1675–F1677, F1678, F1679, F1685–F1692, F1700, F1701, F1775

### 2.10 Money transfer and billing transfers

Two different things share the word transfer. A **money transfer** is a payment you make to Google by bank. A **billing transfer** changes who pays for an account or which invoicing setup it uses.

#### Money transfer (paying Google by bank)
[**Prepay**](14-glossary.md#prepay) means paying money in before ads run, with spend drawing down the balance. A money transfer is one way to prepay. A prepayment can be any amount above the minimum transaction amount for your location and currency [M]. Google emails when 30% of prepaid funds remain [M]. Prepayments, especially bank transfers, can take 24 to 48 hours or up to 2 to 5 business days to show [M].

How to pay correctly, step by step:
1. Open the payment instructions in your account and use exactly those details [M]. Other details may stop Google receiving or matching the payment [M].
2. Generate a reference number for each money transfer; a reused number cannot be processed [M]. You can generate up to 5 reference numbers without sending a payment, after that reuse one you already have [M].
3. Pay to the beneficiary or virtual bank account shown on the Billing settings page, or it may not be matched [M]. Each Google Ads account has its own bank account number or Google IBAN, so check it belongs to the intended account [M].
4. Check with your bank whether it charges fees; Google cannot reimburse them [M].
5. Wait for the confirmation email: a money transfer takes 2 to 5 business days depending on location, up to 30 days in some cases, and the balance confirmation email arrives in 5 to 10 business days [M].

Timing and local rules the help pages give:
| Method or place | What is stated |
|---|---|
| Money transfer, general | 2–5 business days; contact Google after 2 weeks with proof of payment [M] |
| Money transfer without reference number | Up to 30 days [M] |
| Virtual account bank transfer | Usually 2 business days; contact Google after over one week [M] |
| Bank transfer, general | Typically credited within three business days; contact Google after more than five business days [M] |
| iDEAL | Needs a business address in the Netherlands and a bank in the iDEAL network; after a permanent connection interruption, a non-real-time transfer to GlobalCollect takes 5 to 10 business days [M] |
| Japan | Minimum payment JPY 1,000; Pay Easy bank must be supported by Pay Easy [M] |
| Russia | Minimum 100 RUB; 2–3 business days, up to 10 days; report after more than 3 business days; own Google bank details per account [M] |
| Ukraine | Minimum UAH 200; about 5 business days, up to 10 days; own Google IBAN per account [M] |
| Taiwan | ATM limit NT$30,000.00 per day or per transaction depending on ATM; convenience store or post office payment up to 5 business days [M] |
| India NetBanking | Manual prepayment before ads run; usually minutes, up to one business day [M] |
| Card and e-wallet payments | Up to 24 hours (PayPal, GoPay, GCash, AliPay) [M] |

A pro forma invoice (a payment-request document issued before payment) is available only if listed criteria are met: for Russia the account must be a legal entity or individual entrepreneur; for Ukraine prepay by money transfer and a Ukrainian billing address [M]. Bank money transfer and convenience store options are available only if chosen when the account was created [M]. Money transfer is no longer offered to new accounts in some countries, which the passage does not name [M]. Bank details and reports need valid proof of payment attached, with date, amount and currency, beneficiary and the sending bank's name [M]. Keep access to the phone registered with the card or e-wallet, since the one-time code is sent there [M]. When paying by BPAY, write down the biller code and reference number from the billing summary [M].

If a payment is not applied, an alert appears next to the Amount due field on the Billing Summary page [M].

Paying an overdue balance quickly: credit card or real-time bank transfer normally process within 1 working day, and ads can run within 24 hours after processing [M]. Normal bank transfers are not recommended for restarting ads because they take much longer [M]. Real-time bank transfer for overdue balances exists only in some countries such as Austria, Denmark, Finland, Norway and Sweden [M]. To pay: Billing, then Billing transfers, pick the invoice setup, open Summary and click Make a payment [M]. A payment can take up to 24 hours to process fully [M].

Monthly invoicing accounts pay by check or bank transfer [M]. Google no longer accepts bank transfers from bank accounts based in Belarus; affected monthly invoicing accounts lose the ability to advertise from January 24, 2025 [M].

#### Billing transfers (changing who pays)
A billing transfer moves an existing account to a different payer or invoice setup. Use Billing transfers and select Change who pays [M]. If ownership must change and that button is not available, or you have the access level but cannot see the edit option, a billing transfer is needed [M].

Who can do it: for an internal transfer, Admin, Standard or Billing-only access to the paying manager account; for an external transfer, Admin access to the paying manager [M]. The step instructions in the help pages apply only to internal transfers [M]. A transfer is finalized only after its invitations are accepted [M]. Billing transfers is under the Billing menu, and the setup an account uses now shows Current [M]. Bulk billing transfers exist only for monthly invoicing accounts, and in the bulk template BillingActionType=BillingTransfer is the default, so changing it makes the upload fail [M]. If a client account was converted to consolidated billing, past billing data and invoices are under Billing transfers, as are invoices from before monthly invoicing [M]. Significant profile changes or new invoicing setups may require verification or accepting transfer invitations [M].

Effects: active promotional credits do not carry over (see 2.9), and a positive balance is refunded when the payer changes (see 2.8) [M].

#### Related requests
- A request to link to a payments profile expires 7 days after it was made, and up to 2 reminders go to the approver [M]. Withdraw it while it is not approved or rejected [M]. Wait 3 to 5 business days before contacting support [M]. Requests are accepted only for payments profiles with a manager account that has link-management permission [M]. Before approving, check that the requester's email domain matches yours; Google warns when it does not [M].
- A transfer request to a new agency must be approved or denied within 7 days, or it is cancelled and must be started again [M]. API-only accounts and API-only manager accounts cannot be moved to a new manager this way [M].

Sources: F1553, F1554, F1546–F1552, F1556, F1640, F1649, F1693–F1781, F1615, F1486, F1485, F1477, F1629–F1632, F1680, F1681, F1700, F1701, F1748, F1775

### 2.11 Account budgets

Google Ads has more than one layer of spending control. Mixing them up is the most common reason an advertiser is surprised by a bill or by ads that stop. This section separates the layers, then covers the one that is specific to invoiced billing: the account budget.

#### The campaign layer: average daily budget and the monthly limit
A campaign's **average daily budget** is the amount you are willing to spend on that campaign on a typical day. Google does not promise to spend exactly that amount each day. It spends more on days when clicks and conversions are more likely, and less on quieter days [M]. Changing a budget therefore changes both how often your ads are shown and how much you can be charged [M].

The safety rule that makes this acceptable is a monthly ceiling. A campaign's monthly spending limit is its average daily budget multiplied by 30.4 days (the average number of days in a month), and the platform says you will not pay more than that limit [M]. If you spend less than the average daily budget on some days, your monthly cost may be lower than expected [M]. If an ad schedule turns off whole days of the week, the most a month can cost is daily budget × 2 × scheduled days when 15 or fewer days are scheduled, and daily budget × 30.4 when 16 or more are. Since 1 June 2026 pacing tries to spend up to that monthly figure even though the campaign runs on fewer days [M]. To go the other way, from a planned monthly amount to a daily budget, divide the monthly amount by 30 [M].

Worked example [I]: a campaign with a daily budget of $50 USD has a monthly limit of 50 x 30.4 = $1,520 USD. A planned monthly amount of $900 USD gives an average daily budget of 900 / 30 = $30 USD, and a monthly limit of 30 x 30.4 = $912 USD.

What happens when you edit a budget part-way through a day or month:
- On a day with budget changes, the daily spending limit uses the highest average daily budget set that day. The monthly limit uses only the latest budget [M]. The two rules differ on purpose: the daily limit keeps the day's highest value, the monthly limit follows the most recent one [M].
- The platform's example: after $103 USD has been spent and the budget is $10 USD per day for 7 remaining days, the monthly limit is 103 + 70 = $173 USD. Separately, if a $10 daily budget is cut to $5 on the same day, that day's limit is still $20 USD because the higher budget is used (that is, 2 times $10) [M].
- The monthly limit rule also applies to campaigns that use ad schedules [M].
- Changing a campaign's end date counts as a budget change for the monthly maximum, even if the budget number does not change [M].

Common mistake: assuming "daily budget" is a hard daily cap. The platform's wording is that it is an average, with the monthly figure as the hard ceiling [M].

Related notes. Pay-per-lead campaigns have no daily spending limit; daily spend can vary on busy days but stays inside the monthly limit [M]. For Smart campaigns, spend in a month will not exceed the maximum monthly budget [M]. If one ad group stops serving, check the daily budget of the whole campaign, because the budget belongs to the campaign, not the ad group [M].

Sources: F1783, F1784, F1785, F1786, F1787, F1788, F1789, F1790, F1806, F1852, F1853, F1883, F1884, F1885, F1972, F2595, F2596, F2599

#### Campaign total budgets
A **campaign total budget** is an alternative to the average daily budget. You set one amount for a fixed run of 3 to 90 days [M]. It is designed for Search, Shopping and Performance Max campaigns [M]. It has no daily spending cap, and it is a hard cap on total spend for the whole duration [M]. If you change the total or the end date of a live campaign, the system recalculates the daily spend needed, so the platform advises against changing either after the start [M]. An existing average-daily-budget campaign cannot be switched to a total budget; you need a new campaign [M].

Sources: F1791, F1792, F1793, F1794, F1795, F1796, F1797

#### What an account budget is
An **[account budget](14-glossary.md#account-budget)** is a spending cap placed on the whole Google Ads account, across all campaigns, for a date range you choose. It exists only for advertisers whose payment setting is **[monthly invoicing](14-glossary.md#monthly-invoicing)** (Google bills you after the fact and you pay an invoice) [M]. Accounts on other payment settings do not have account budgets [M].

How it behaves:
- It caps the amount billed across all campaigns at the amount you choose. With a $100,000 USD account budget you are not billed more than $100,000 USD [M].
- Spend on an account budget can be higher than the amount billed [M]. The Account budget column shows the total requested or approved, and the amount spent can exceed it when a credit was added to the budget [M].
- When the actual account budget, including any applied credit, is used up, or when its end date is reached, all campaigns stop and no ads serve [M].
- An account budget does not spread spending across campaigns or across time. Each campaign's average daily budget does that [M]. To spread an account budget across a month, divide each campaign's planned amount by the number of days [M].
- Choosing **Unlimited** as the budget amount means total spend is not capped by the budget; spend is then limited only by each campaign's average daily budget [M].
- When a budget has both an end date and an amount, daily spend is still controlled by the campaign average daily budgets, and the amount is an additional limit for that time frame [M].
- Other advertising services, such as time-based YouTube reservations, are not charged against the account budget. Their charges can go over account-budget limits and appear on a separate invoice page [M]. Surcharges and the Local Ads Adjustment are added on top of the account budget if one is set [M].

Worked example [I]: an account budget of $10,000 USD runs 1 June to 30 June, and three campaigns each have a $100 average daily budget. Daily spend is limited by those campaigns (up to about 3 x 100 = $300 per day on average). The account budget stops everything only if total cost reaches $10,000 before 30 June, which at that rate would take roughly 33 days, so the end date would normally come first.

Where it appears: select the Billing icon in the left menu, then Account budgets, to see budget status [M]. A green plus sign appears after a credit adjustment or detected invalid clicks and shows extra budget available to spend [M]. A red minus status is temporary and clears once the added budget reaches the available budget line [M]. For monthly invoicing accounts, credits and other adjustments applied to the account are found in the same Account budgets area [M]. If a product issue on Google's side stopped ads from serving or from spending the daily budget, credits are not taken into account when judging it [M].

Common mistakes: expecting the account budget to pace spending; forgetting that ads do not go live before the budget's start date even if campaigns are ready [M]; and assuming the budget can be extended after its end date (existing budgets can only have budget added if they have not reached their end date) [M].

Sources: F1803, F1804, F1816, F1820, F1847, F1848, F1849, F1850, F1851, F1854, F1859, F1862, F1868, F1869, F1870, F1871, F1872, F1873, F1874, F1886, F1887, F1888, F1889, F1890, F1891, F1892, F1893, F1894, F1971

#### Creating and editing an account budget
Requirements and steps:
1. You need Admin, Standard or Billing-only access to the paying manager account (the manager account that pays for the client account) [M].
2. The paying manager account must already be linked to the payments profile [M].
3. Set the requested start date as early as is sensible. The platform recommends as soon as possible so ads can go live, because ads wait for the start date [M]. The end date is optional [M].
4. Choose the contract. To use the existing one, choose Use master service agreement [M]. After a master service agreement (MSA) is accepted, it applies automatically to all future account budgets linked to the profile [M]. If you instead create a budget service agreement (BSA) when creating the budget, you set that budget's amount and date range in the agreement, and each BSA must be accepted by email [M].
5. From a manager account's Summary page, the +Budget button creates a new budget for a client account [M].

Related access facts: a linked manager account can view all billing setups and budgets in its hierarchy [M]. In a manager account, the Paying manager column can be added to the Budgets page to show who pays for each linked account [M]. Purchase order (PO) numbers can be added to a monthly-invoicing account that has an active account budget, and when changing a PO number you pick the account budget that was in use when the costs were accrued [M].

Editing, ending and cancelling:
| Action | What it does |
|---|---|
| Edit | Change the amount, end date, name, purchase order or notes [M] |
| End | Ends an active account budget order [M] |
| Cancel | Removes a budget that is pending activation or review [M] |
| Add funds | Adds funds to the associated account budget [M] |

A past account budget cannot be edited if more than 90 days have passed since its end date, if another live budget is active in the account, or if a new active budget was created above it [M]. Incomplete budget or billing setups should be finished and used-up budgets topped up to avoid disrupting campaigns [M]. When a status shows Action required, check budgets or URLs manually and resume or edit as needed [M].

Agency tools: the Prisma budget integration (Mediaocean's planning tool) creates budgets only at the Ads account (Customer ID) level, not at campaign or ad group level [M]. Account Budget Controls force a manual approval workflow and are not compatible with Prisma, so they must be deactivated before a Prisma budget can be created [M]. The agency must submit a written request to Ads support, from a person with the right authority at the agency [M]. Removing them changes the whole payments profile and applies to every Ads account billed to that line of credit [M]. For Prisma errors, contact the Mediaocean representative first [M]. In January 2024 the Google Ads Purchase Order character limit rose from 80 to 750 characters [M].

Sources: F1807, F1808, F1809, F1810, F1821, F1822, F1823, F1824, F1825, F1826, F1827, F1828, F1829, F1830, F1831, F1832, F1833, F1841, F1856, F1857, F1858, F1860, F1861, F1895, F1899, F1900, F1967, F1968, F1970, F2185

#### Managing many budgets in bulk
A manager account can create and edit account budgets through a spreadsheet upload. Rules from the platform's help pages:
- Bulk billing actions need admin access to a manager account, and the uploading user needs the same permission they would need to do the action by hand [M]. Edits reach only accounts below the manager account you are signed into [M].
- A spreadsheet can hold at most 500 rows, counting headers and instructions, so split uploads when you have more than about 475 budgets [M].
- Every row needs a Google Ads Customer ID, or that row fails [M]. Budget Amount is a whole number with no commas, or Unlimited for no spending limit [M].
- Dates use YYYY-MM-DD. Start Date can be Now, which activates the budget once the upload is approved. End Date can be blank or None for a budget that runs until its limit is reached [M].
- Purchase order: letters and numbers only, no spaces or special characters, in the edit template; the new-budget template also allows dashes [M].
- Keep the BillingActionType=NewAccountBudgets parameter unchanged when adding budgets or the upload fails [M]. Changing BillingActionType=BillingSignup also makes a bulk upload fail [M].
- If dates conflict with existing budgets, that row errors, unless AutoFixBudgetOverlap=True is used, which cancels the existing overlapping budget and schedules the new one [M].
- Without the service agreement and approver parameters, budgets use the agreement already on file [M].
- Editing needs an Account Budget ID on every row. Entering TRUE in Delete budget permanently deletes the budget, and this cannot be undone [M].
- Errors are reported per row, so successful rows still apply. Start with a Preview to check for errors [M]. Errors show under Tools > Bulk Actions > Uploads [M]. "Download all budgets" includes accounts under sub-managers; plain Download covers only directly managed accounts [M].

Sources: F1802, F1913, F1915, F1916, F1917, F1918, F1919, F1920, F1921, F1922, F1923, F1924, F1925, F1926, F1927, F1928, F1929, F1930, F1931, F1932, F1933, F1934, F1935, F1936, F1937, F1938, F1939, F1940, F1941, F1942, F1943, F1944, F1945, F1946, F1947, F1948, F1949, F1950, F1951, F1952, F1953, F2086

#### Prepayment, credit limits and credits
For accounts that prepay, the platform recommends prepaying 30 times the combined average daily budgets of the campaigns [M]. Example from the help pages: an average daily budget of $2,000 USD with a $10,000 USD prepayment covers 5 days [M]. Worked example of the recommendation [I]: campaigns totalling $400 USD per day give a recommended prepayment of 30 x 400 = $12,000 USD.

Stored excess credits are applied to ad spend in later months, up to the balance [M]. Remaining credit is shown after tax: $110 USD displayed with a 10% tax rate leaves $100 USD for advertising [M]. On accounts with a credit limit, Google emails you when the limit is nearly reached, but only if you opted into payments-related emails, and you can ask for an increase by replying or contacting your Google representative [M]. For a one-time-use card, set its limit $1 USD above the amount to be charged; to charge $300 USD, set $301 USD [M].

To see daily cost for the whole account in the Billed cost report, delete the Budget name column; to see selected campaigns, filter by Budget name [M]. Ads only run once billing information has been entered and submitted [M]; setting up Google Ads takes three steps: business information, campaign goals and budget, and payment details [M]. A campaign is needed before a new account can serve ads [M]. For new campaigns, Google suggests Maximize Clicks so bids are set automatically to get as many clicks as the budget allows [M].

Sources: F1805, F1835, F1836, F1837, F1838, F1840, F1842, F1843, F1844, F1845, F1877, F1963, F1964, F1969

### 2.12 Account limits

"Limits" in Google Ads means two different things: caps on how many accounts and objects you can have, and a temporary cap on how much an account may spend. This section covers both.

#### How many accounts a manager account can hold
A **manager account** (also called MCC, "My Client Center") is an Ads account whose only job is to run other Ads accounts. Linking a client account to it lets the manager view and manage it. You can link new and existing accounts, and other manager accounts [M]. To link, enter each Customer ID; for several accounts, put one ID per line [M]. You can also create new accounts directly from a manager account, which links them automatically [M]. A linked manager can be made the manager of some client accounts, creating a sub-manager [M].

The limits:
| Limit | Value |
|---|---|
| Non-manager accounts linked to one manager account, active, inactive or canceled | 85,000 [M] |
| Manager accounts that can directly manage one Google Ads account | 5 [M] |
| Google Ads accounts associated with one email address (manager accounts count) | 20 [M] |
| New Google Ads accounts created per week | 2,500 [M] |
| Google Ads accounts one Merchant Center account can link to | 500 [M] |

The number of active accounts depends on spend. The highest total monthly spend of the client accounts in the last 12 months sets the top manager account's maximum number of active accounts [M]:
| Highest total monthly spend, last 12 months | Active non-manager account limit |
|---|---|
| Under $10,000 USD | 50 [M] |
| $10,000 USD to under $500,000 USD | 2,500 [M] |
| Over $500,000 USD | No separate active-account limit; only the 85,000 total applies [M] |

Rules that follow from this:
- All active and inactive accounts under the top manager count toward the limit [M]. Canceled accounts do not count toward the active limit, but may still appear in the total until fully removed [M].
- A new manager account with no spend starts at 50 [M]. With under 12 months of history, its limit is based on the data available so far [M].
- A high-spend month stops the maximum from falling for at least 12 months, even if spend later drops under $10,000 USD [M]. If spend never reaches $10,000 USD over 12 months, the maximum drops back to 50. If it reaches at least $10,000 USD at the next review, the maximum stays for another 12 months [M].
- If the limit falls below your current count, you keep the extra accounts but cannot link or create new ones until you are back under [M].

Worked example [I]: a manager account whose best month in the last 12 months was $12,000 USD may have up to 2,500 active accounts. If every month in the following 12 months stays under $10,000 USD, the limit falls to 50 at the review. If it holds 400 accounts by then, it keeps them but cannot add more until it is under 50.

Common mistake: assuming the limit is based on the current month. It is based on the best month over the last 12 [M].

Sources: F2012, F2014, F2018, F2019, F2020, F2025, F2026, F2027, F2029, F1898, F1902, F1903, F1904, F1905, F1906, F1907, F1908, F1909, F1910, F1911, F1912, F2036, F2146, F2259

#### Access, linking and unlinking
Users of linked client accounts cannot reach the manager account or other accounts linked to it [M]. Users cannot change manager accounts that sit above the manager they have access to; a manager below another manager cannot have its settings changed by its own users [M]. Standard access lets a user view, edit and manage any part of the manager account except hierarchy management, which needs Administrative access [M]. Email-only access receives notification emails and cannot change the account [M].

Unlinking: after it, the manager loses access to the client [M]. Administrative users of a client can unlink at any time [M]. A manager can unlink a client at any time, provided the client has at least one user with access or is linked to a manager with administrative ownership [M].

The manager's Notifications page lists alerts for managed manager accounts and linked clients, and can be filtered by type, accounts, managed account type, account name or Customer ID [M]. It does not show every client alert, so check each client account directly [M]. Resolved issues should appear in client accounts within 24 hours or less [M].

Newly created accounts cannot use URLs in the account name [M].

Sources: F2013, F2016, F2030, F2032, F2033, F2034, F2035, F2041, F2043, F2044, F2258, F2262, F2263, F1973, F1974

#### Object limits inside an account
| Object | Limit |
|---|---|
| Shared budgets per account | 11,000 [M] |
| Dynamic custom feeds, and each dynamic feed type on the page | 110 [M] |
| Assets in one dynamic flights feed asset set | 2 million [M] |
| Assets across all page feeds (default) | 5 million [M] |
| Ad group targeting items (keywords, placements, audience lists) | 5 million [M] |
| Placements added at one time in the Google Ads UI | 5,000 [M] |
| Placements added at one time through the API | 20,000 [M] |
| Data Manager connections across all destinations | 100 [M] |

Manager-account exclusion lists can be applied only at account level to sub-accounts [M].

Experiments and limits: creating an experiment duplicates the base campaign's ad groups, ads, keywords and targets, and the duplicates count toward the account-level limits [M]. Google cannot currently approve limit increases for experiments, so total base plus experiment ad groups, ads, keywords and dynamic ad targets must stay under the limits to avoid Limit Exceeded errors [M].

Sources: F1878, F1879, F1880, F1881, F1882, F2017, F2021, F2022, F2023, F2024, F2292, F2293, F2294

#### The temporary daily spending limit
Separately from budgets, Google Ads may apply a **temporary daily spending limit** to an account when it detects unusual or suspicious activity [M]. It overrides the campaign budgets you set [M]. In some cases it may stay for about 8 weeks, but it is typically temporary and may be adjusted or removed automatically during review [M]. The account owner gets in-account and email notices [M]. It is removed once the account is confirmed safe or the underlying reason (for example a payment issue) is fixed, and after you complete the steps it should be removed within 5 business days [M]. If the account has a credit balance, the standard steps may not remove it, and it may stay until the remaining credit is spent [M].

Mistake to avoid: raising campaign budgets to fix low spend while this limit is active. The limit overrides them [M].

Sources: F1954, F1955, F1956, F1957, F1958, F1959, F1960, F1961, F1962

#### Consolidated billing limits
Consolidated billing (one invoice for several accounts) requires a manager account, which you must have or create [M]. The account must meet the minimum-spend criteria within the last 12 months [M]. Accounts using Manager Defined Spend (MDS) cannot use consolidated billing [M]. It is not available to media agencies and will no longer be offered to advertisers in France [M]. Accounting documents are issued per Google Ads account, so each account gets its own set even when linked to a manager [M].

Sources: F1866, F1867, F1998, F2010, F2284

### 2.13 Account suspensions

A **[suspension](14-glossary.md#suspension)** is Google's action to stop an account from advertising. It is different from a pause: an account temporarily paused for payment checks is not suspended [M]. While suspended, an account cannot run any ads in any location, though you can still view it and its reports [M].

#### Why accounts get suspended
| Cause | What the platform says |
|---|---|
| Billing problems | An account is suspended for billing-information problems or advertising policy violations [M]. Billing reasons include promotional code abuse, a chargeback request, suspicious payment activity and an unpaid balance [M]. Unpaid monthly invoices can suspend products and services [M]. |
| Chargebacks | Asking your bank or card company to reverse a valid Google Ads charge can get the account suspended [M]. Reversing a charge that was paid against a legitimate balance can do the same [M]. |
| Declined payment method | A declined method can be disabled, which can stop ads or lead to suspension [M]. |
| Policy violations | Several violations or one serious violation can suspend an account [M]. Egregious policies (circumventing systems, coordinated deceptive practices, counterfeit, malicious software) lead to immediate suspension with no prior warning [M]. For a first violation of other policies, Google may email a warning and allow time to fix it [M]. |
| Under-18 users | An account with only under-18 users and no manager is suspended; ads stop serving once the current billing cycle ends, and billing stops then too [M]. |
| Sanctions | Accounts based in a location newly subject to OFAC sanctions (US Treasury sanctions) are suspended; those affected get an email, with no grace periods or exceptions [M]. Manager accounts based in embargoed countries or territories are suspended and their managed accounts may be too [M]. |
| Related accounts | Accounts sharing an email, payment method or manager account with a suspended account can be suspended [M]; accounts suspended because linked accounts used the same identity documents are reinstated automatically once those accounts' appeals succeed [M]. |
| New accounts | Any new account created after a suspension may also be suspended [M], so reinstate the old account first [M]. |
| Ad Grants | A Google Ad Grants account can be suspended for not following Grants policy [M]. |
| Security | Ads do not serve during billing verification or a temporary suspension for security concerns such as an account takeover [M]. |
| Vehicle ads | Vehicle availability mismatches can lead to a warning or suspension; to show availability, submit only the built_to_order sub-attribute, otherwise vehicles are treated as in stock [M]. |

Suspended in other senses: suspended or unverified locations do not sync to Google Ads [M], and offers tied to a suspended listing cannot show [M]. For a Smart campaign stopped by an embargo, change its location targeting so ads no longer show in the embargoed place to restart [M]. If an app was suspended or removed, check its status in Google Play Console or Apple App Store Connect [M].

Sources: F2046, F2047, F2048, F2049, F2050, F2051, F2055, F2056, F2060, F2061, F2065, F2066, F2067, F2068, F2073, F2077, F2078, F2079, F2081, F2082, F2083, F2088, F2091, F2092, F2095, F2097, F2104, F2105, F2106, F2107, F2108, F2015, F2063, F1897, F2270, F2084

#### What you can still do while suspended
Suspended accounts are read-only except for a short list of actions [M]: make a payment, download tax documents, add a payment method, cancel the account, claim refunds, appeal the suspension, complete advertiser verification and update security settings [M]. Where an account is suspended for an unpaid balance, "Suspended" in billing terms means the invoices that must be paid to reactivate it [M].

Sources: F2054, F2057, F2058, F2059, F2098, F2099, F2100, F2101, F2102, F2103

#### Appeals and reinstatement
A suspension is permanent unless a successful appeal reinstates the account [M]. Reinstatement happens only in compelling circumstances, such as a mistake [M]. Accounts are suspended at detection with no prior warning [M].

Appeal rules:
1. Make sure the information in the appeal is correct, or the review cannot work [M].
2. Include the 10-digit individual account ID, not the Manager (MCC) ID [M].
3. Submit one appeal at a time [M]. An account can have at most 3 appeals per week, and a new one cannot be filed while a previous one is in review [M]. Each ad can be appealed at most 3 times [M].
4. Do not file many appeals for the same suspension: they may not be processed, and if appeals are seen as misused, Google may pause processing of certain appeals for 7 days [M].
5. Selected advertisers who fail identity verification 3 times cannot appeal a suspension [M].
6. For a sanctions suspension you believe is wrong, use the appeal form [M]. Partners-program appeals are reviewed on a rolling basis, with the outcome emailed, usually within a few weeks [M].
7. If the cause was an outstanding balance, clear it; review and reactivation can take 24-48 hours afterwards [M].

Worked example [I]: an advertiser files one appeal on Monday, and it is under review on Wednesday. They cannot file another until the review ends; across the week they could have at most 3.

When a suspension is a temporary security hold during a compromise, see 2.14. Practitioners give the same advice as the platform: appeal rather than open a new account (see the evidence block).

Sources: F1992, F2062, F2069, F2070, F2071, F2072, F2076, F2080, F2085, F2089, F2093, F2094, F2096, F2168, F2275, F1896, F2178

### 2.14 Compromised accounts

A **compromised account** is one where someone without permission has gained access, for example through a stolen password or a hijacked user. The harm is spend you did not authorize. This section covers what Google does, and what you do.

#### How it is detected and what Google does first
If Google suspects a compromise for any reason, the account is temporarily suspended to stop ads from serving [M]. Detected unauthorized access attempts also lead to a temporary suspension to protect against unauthorized charges [M]. If suspicious or unauthorized payment activity is detected, Google may limit spend or suspend the account [M]. Suspicious users are restricted to read-only while an investigation is pending [M].

When unauthorized activity is confirmed, Google immediately secures the account [M]. The cleanup, as the platform describes it:
- Only campaigns created or modified by the unauthorized user are paused [M]; a campaign created by a compromised user is usually paused immediately [M].
- Compromised and unauthorized users are removed, and unauthorized user or manager invitations are deleted or revoked [M].
- Unauthorized manager accounts are unlinked and new unauthorized sub-accounts get a spending limit of zero [M]. If a compromised user unlinked your manager account, the link is re-established [M].
- An unauthorized billing profile is flagged for removal [M].
- If a compromised user changed a legitimate user's permissions, Google tries to restore them [M].

Sources: F2075, F2114, F2125, F2126, F2127, F2128, F2129, F2130, F2148, F2151, F2152, F2153, F2163, F2169

#### What you do: steps
1. If you believe the account is compromised, report it to Google Ads as soon as possible, and gather the listed evidence first [M].
2. For an unrecognized charge, first check whether it comes from a Google Ads account you own or manage [M]. If the charge looks unauthorized, review user access in the account and remove suspicious users [M].
3. Each user should turn on 2-Step Verification on their own Google Account [M]. Administrators must re-authenticate with MFA (multi-factor authentication) or 2-Step Verification and change or reset the Google account password; this is a required step [M].
4. Unlink unauthorized manager accounts (MCCs) and limit legitimate ones to the permissions they need [M].
5. Review the change log. Only Admins who held the role before the confirmed compromise date can approve change log requests [M]. If access was limited to one sub-account, that account's administrators choose the remediation; if gained at manager level, only administrators at that manager level can approve it [M]. The account stays suspended until the change log is reviewed and a remediation decision is made [M].
6. After you submit a remediation choice, the account returns to its state before the compromised date and interim manual changes are erased; the system reverts unauthorized structural changes after approval [M]. Multi-party approval means a second account administrator must verify sensitive changes [M].
7. Ask for reimbursement only after the account is reactivated and 2-Step Verification is on [M]. Credits for unauthorized charges appear as a Service Adjustment on the next monthly invoice [M]. Credit adjustments for unauthorized activity during security breaches go through the security appeal process, not the diagnosis tool [M].

Related: a chargeback on unauthorized activity in an account you do not recognize typically leads Google to suspend that account once the bank notifies it [M]. A manager account under review for policy violations or unauthorized activity cannot currently be linked to a payments profile until review is complete [M]. Using 2-Step Verification is recommended before switching to monthly invoicing [M]. Irrelevant certification recommendations can be dismissed and otherwise disappear after 30 days [M].

Common mistake: raising a chargeback with the bank before telling Google, which can itself lead to suspension [M].

Sources: F2055, F2111, F2112, F2113, F2120, F2124, F2142, F2149, F2150, F2154, F2155, F2156, F2157, F2158, F2159, F2160, F2161, F2162, F2164, F2165, F2166, F2167, F2090

#### Verification checks that look similar
Verification is not the same as compromise, but it also blocks ads, so learners confuse them.
- Payment verification: click Complete Payment Verification on the account's right-hand panel [M]. The verification charge or hold is temporary and refunded within 30 days; it should appear right away but can take up to 7 days to show in recent transactions [M]. An image you upload must show only the document [M]. After submission, verification can take a few days [M]; identity submissions are reviewed within 2 days [M].
- In India, card verification may show a temporary 2.00 INR authorization, which is not a real charge [M]. From 1 January 2025, Vietnam requires all cardholders to complete KYC verification and update biometric data with their bank [M]. Google may also ask for a small prepayment for verification at sign-up [M].
- After a change of payer, advertiser verification must be completed again even if previously verified [M]. Check the deadline in the in-account notification or the advertiser verification page under Billing [M].
- Business verification for some advertisers: extra checks apply only to some businesses, depending on service category and location [M]. You have 30 days from campaign activation to finish tasks; after that the campaign becomes Not Eligible and ads are blocked [M]. Eligible (Limited) with verification required soon means the campaign runs but tasks are unstarted or a previous check failed [M]. Documents are typically reviewed within up to 7 business days while ads keep running [M]. To resume paused ads, finish the remaining tasks on the Advertiser Verification tab [M].
- Locksmiths and garage door services get no 30-day grace period, must pass all checks first, and need advanced verification including business video verification [M].
- Business Representative Affiliation check: enter an email associated with the organization; if its domain matches the Dun & Bradstreet entry, a one-time passcode is sent there [M]. If not, affiliation can be confirmed by uploading a business registration document and completing an identity check [M]. A DBA (doing business as) document can be submitted upfront and is reviewed manually within 48 hours [M]. Google regularly syncs the Business Profile name and address with the details verified in Google Ads [M].

Sources: F2115, F2116, F2117, F2118, F2119, F2121, F2122, F2123, F2131, F2132, F2133, F2134, F2135, F2136, F2137, F2138, F2139, F2140, F2141, F2143, F2144, F2145, F2216, F2217, F2218

### 2.15 Contacts and settings

This section collects the account settings that decide who gets billing emails, what appears on invoices, which payment methods are offered, and which taxes apply. Most are found under the Billing menu, then Settings.

#### Billing contacts and who can change what
- The Settings page shows the billing address, payments profile ID and contact information [M]. Each billing contact can be set to receive all email, administrative email only, or none [M]. Some billing email links, such as verification or opt-out links, expire [M].
- To add a contact, use Add a new user in the Payments users section under Settings [M]. Only Admin users can add a payments user; others must ask an Admin or contact Google Ads support [M].
- During setup a company contact must be chosen to accept the terms and conditions; that person becomes the primary billing contact and needs an email address linked to a Google account [M]. For Mexico agency/advertiser changes, requests to change the primary party must include the Customer ID, advertiser's legal name, tax address, RFC number, and billing contact name, email and phone, and the primary contact email must be a company domain linked to a Google account [M]. In Mexico, prepayment accounts where the agency is primary must be changed so the advertiser is primary, by contacting Google [M]. The Ads Campaign Report goes to payment profile contacts at the start of each month [M].
- If Google cannot find or apply a payment, it may contact the Payments contacts [M]. Billing account reviews usually take 3-5 business days; watch email and the primary billing contact for requests [M]. Collections email replies average 2 business days [M]. For unapplied adjustments, one option is to contact the collections team and say how to apply them [M].
- Change who pays: open Payer Details in Settings under the Billing menu and scroll down [M]. You need Ads Admin or Billing access, or Payment user Admin or Edit access, to see the button [M]. Only invoicing accounts can change this setting, and the manager needs admin, standard or billing access [M]. If the button stays unavailable, contact support [M]. Afterwards advertiser verification must be redone (see 2.14).
- For Organization-type accounts, Admin or Billing access is needed to add or edit a payment method [M]. Check a requester's email domain spelling carefully, since similar-looking characters can differ [M].
- Unused credits can be transferred only in full and to one destination payments account at a time [M]. US agencies on Sequential Liability must use the Advertiser name/address option, not Bill-to [M].

Sources: F1811, F1812, F1817, F1818, F1819, F1839, F1987, F2172, F2173, F2174, F2176, F2177, F2182, F2183, F2184, F2208, F2209, F2210, F2215, F2220, F2234, F2235, F2253, F2254, F2261, F2274

#### Business address, bill-to details and invoice documents
- You can edit billing information at any time; changes appear on future statements, not issued ones [M]. Already generated invoices cannot be changed even if the address was wrong, though from January 2022 invoices may be regenerated with updated details after a cosmetic change such as a name or address update [M]. The bill-to name can be edited at any time for future invoices [M].
- A Google Ads account has only one business address [M]. It is changed under Business name and address in the Payer details section of Billing Settings, and updating it changes the address printed on documents [M]. The mailing address is separate and changing it does not change the business address [M]. The bill-to address setting is in the Payments account section [M]. A postal address route in older menus: Billing tab, Billing Preferences, Primary Payment Details, Edit, Postal Address [M].
- Accounts created with a DNI as an individual can edit the business address at any time [M]. Otherwise support needs a legal document proving the change [M]. To change an Argentine CUIT number (or CUIT and address) the account must have no balance before contacting support [M]; a specialist then contacts you within 2 business days [M].
- To receive documents at a new mailing address, change it at least 15 days before month end; wait 24 hours before asking for duplicate hard copies [M]. Hard copies received by mail are signed and stamped, unlike downloaded PDFs [M].
- China: Google can bill at most 99,000 CNY per Fapiao, so larger invoices are split [M]; to change the e-fapiao recipient, contact Google at least 3 business days before month end [M]. Personal tax status receipts go electronically to the verified email of the primary payments contact [M].
- Ukraine: accounting documents go to Individual entrepreneur, Business or Personal tax status accounts with a Ukraine billing address [M]. The Act of Acceptance is sent through VCHASNO to the primary Payments contact from the 5th of each month, and a signed hard copy is mailed (postal delivery up to 14 business days) [M]. Entrepreneur and Business accounts must countersign [M]. To appeal or correct a rejected VCHASNO document, contact support within 3 business days; if not, services are deemed fully provided [M].
- The Business Profile street address must be no more than 80 characters, and address line 1 is required [M]. The same Business Profile can be linked to several Google Ads accounts, even under different managers [M].
- Creating a new payments profile after setup needs the billing address, VAT status and contact details [M].

Sources: F1988, F2179, F2180, F2190, F2191, F2192, F2193, F2194, F2195, F2196, F1846, F1999, F2197, F2198, F2199, F2200, F2201, F2202, F2203, F2204, F2205, F2206, F2207, F2211, F2212, F2213, F2214, F2222, F2233, F2257

#### Country, currency and time zone
The country and time zone chosen at setup affect reports, statistics and billing [M]. The account time zone cannot be changed after setup, and a manager account's time zone, set when it is created, is used for reporting and billing and cannot be changed later [M]. The time zone does not change where ads may show [M]. Google recommends your local time zone so the budget cycle ends when your day ends [M]. Transactions are always shown in Pacific Time, even if the account uses another time zone [M]. Some alerts update once a day at 2 am in the advertiser's local time zone [M]. A change to a conversion count setting applies only to future conversions [M].

Worked example [I]: an account set up in a time zone eight hours behind your actual location will end its "day", and reset daily budgets, eight hours off your own working day, and you cannot correct that without a new account.

Sources: F2232, F2255, F2260, F2264, F2265, F2266, F2267, F2268, F2269, F2186

#### Taxes that depend on the billing address
| Billing address | Rule |
|---|---|
| Outside the European Union | Google cannot charge VAT [M] |
| Russia | 20% VAT on all costs, with no exceptions [M] |
| India (Haryana bill-to) | CGST and SGST at 9% each; all others pay IGST at 18% [M]. GSTIN required for business accounts, optional for individuals [M]. Old invoices keep their GSTIN; after a legal address change you may request regeneration [M] |
| Kenya | From 1 February 2023, 16% for Kenyan billing addresses [M] |
| Nepal | From 1 November 2023, 13% VAT unless business use is declared and Google has the PAN [M] |
| Canada | Google Canada accounts pay sales tax based on billing address [M] |
| Indonesia | Payments profile name and address must match the tax registration for the NPWP or NITKU [M]; individual accounts must give a NIK [M] |
| Vietnam | Google does not support a Form No. 04/SS-HDDT address-change declaration [M] |
| Russia, company name change | Needs a scanned tax certificate with the tax IDs and registered name [M] |

Worked example [I]: $1,000 of ad costs for an advertiser with a Russian billing address adds 20% VAT, so $200, for a total of $1,200. For a Haryana address, CGST 9% plus SGST 9% is also 18%, the same total tax as IGST.

Sources: F1855, F2001, F2002, F2221, F2223, F2224, F2225, F2226, F2227, F2228, F2229, F2230, F2231

#### Payment method availability by billing address
Whether a method appears depends on billing country, currency, and the payment setting. A method not offered usually fails one of these tests.
| Method | Requirement | Minimum or other limit |
|---|---|---|
| Pix | Prepay, Brazil address, BRL [M] | Boleto temporarily unavailable for new Brazil accounts [M] |
| Banelco, PagoMisCuentas.com | Argentina address, ARS [M] | |
| DineroMail | Prepay, Mexico address, Mexican peso [M] | |
| NetBanking | Indian billing address and Indian bank account [M] | Contact Google if not shown after more than one business day [M] |
| PayPal, Australia | Australian address, AUD or USD [M] | Contact Google if not shown after 24 hours [M] |
| PayPal, UK | UK address, GBP [M] | |
| PayPal, Indonesia | Indonesian address, USD [M] | |
| PayPal, Philippines | Philippines address, PHP or USD [M] | |
| TrueMoney Wallet | Thailand address, THB [M] | 400 THB [M] |
| ASSIST | Russia address, RUB [M] | |
| MoMo e-Wallet | Vietnam address, VND [M] | 170,000 VND [M] |
| GoPay | Indonesian address, IDR [M] | 100,000 IDR [M] |
| GCash | Philippines address, PHP [M] | 600 PHP [M] |
| AliPay | Chinese address, CNY [M] | 100 CNY [M] |
Wallet providers may apply their own further limits [M]. Taiwan convenience-store payment is at any 7-Eleven, post office payment at any Chunghwa Post office [M]. A PayPal insufficient-funds error can also appear when a PayPal wallet limit such as a daily limit is exceeded [M]. Check with the bank for per-transaction limits before paying [M].

General rules: advertisers can pay at any time with any method available to them [M]. One-time-use cards must carry a Visa or MasterCard logo [M]. A primary method used by other subscriptions may not be removable until removed from those services [M]. The payment setting switch may not be available in every account if you have more than one [M]. Sometimes a new method must be added before the old one can be removed [M]; adding a backup is highly recommended [M]. When re-enabling a declined method, check card number, expiry, CVV and billing address [M]. A temporarily unavailable method also needs 4 weeks of policy-compliant activity [M]. For India, the RBI (Reserve Bank of India) card storage change applies from 1 October 2022 to billing addresses in India, and one way to avoid interruption is a new RBI-compliant primary method [M].

Sources: F1798, F1863, F1864, F1865, F1965, F1966, F1996, F1997, F2003, F2004, F2005, F2006, F2007, F2008, F2009, F2087, F2175, F2187, F2188, F2189, F2236, F2237, F2238, F2239, F2240, F2241, F2242, F2243, F2244, F2245, F2246, F2247, F2248, F2249, F2250, F2251, F2252, F2271

#### Other settings
If an ad is still under review after 2 business days, contact Google [M]. A Smart Mode account can be switched to Expert Mode at any time, which allows other campaign types; a manager can link and unlink Smart campaign accounts at any time [M]. The pay-per-lead onboarding flow is only for certain new advertisers setting up Google Ads for the first time [M]. Conversion count setting cannot be edited for app install conversion actions; elsewhere open the action's Edit settings, click Count, choose One or Every, then Save [M].

Sources: F1875, F2171, F2219, F2256, F2272, F2273

### 2.16 Reconciling bookings

Most Google Ads billing is charged on clicks or impressions that Google measures itself. Two cases differ: hotel **commission (per stay)** campaigns, where Google cannot see whether a guest actually completed the stay and so needs the hotel's report; and **reservation** buys, where the price is agreed in advance. This section covers both.

#### Commission (per stay) reconciliation
**Reconciling** means telling Google which bookings were completed, changed or cancelled, so that you are billed only for stays that happened. Commission (per stay) must be enabled for an account through the Google Account team [M].

Rules:
1. Reconcile each booking with Google within 45 days of checkout [M].
2. Bookings you do not reconcile are assumed completed 45 days after checkout, and you are billed for the completed stay [M].
3. Bookings become billable 45 days after checkout. Reconciling early does not bring billing forward [M].
4. Worked example from the help pages: a booking with a March 1 checkout must be reconciled on or before April 14 [M].
5. Conversion retraction (withdrawing a conversion) does not currently remove bookings from the commission reconciliation report, so reconcile those bookings explicitly [M].

The reconciliation file: each Google Ads account (Customer ID) needs its own file, and reports from several accounts must not be combined [M]. Byte order marks are allowed, but not required [M]. The Order ID comes from the transaction_id parameter in the conversion ping [M]; guest personal data such as phone numbers or emails must not be placed in it [M]. Upload errors and rejected rows are shown on the Uploads page under Tools > Bulk Actions > Uploads [M].

Common mistake: assuming silence is safe. An unreconciled cancelled booking is billed as completed [M].

Sources: F1799, F1800, F1801, F1802, F1983, F1984, F2170, F2277, F2278, F2279, F2280, F2281, F2282, F2283

#### Reservation buys
Reservation is advertising bought for a fixed price or volume in advance, rather than bid for in an auction [I]. Facts for YouTube reservation:
- It can be bought in Google Ads Reservation or through Display and Video 360 Instant Deals; other reservation products must still be bought through a Google representative [M].
- Billing bases are CPM (cost per thousand impressions [I]), fixed CPH or fixed CPF (the help page does not expand these two abbreviations) [M]. CPM reservation campaigns are charged only for impressions actually delivered, not over-delivered impressions [M].
- YouTube Select Lineups let eligible clients target the top 1% of popular YouTube channels in a market, and can be targeted only when creating a premier reach reservation campaign [M]. Shorts ads through reservation are available only with YouTube Select Shorts [M].
- Surcharges on YouTube placements bought on a reservation basis are added once at the end of each month and paid with your next charge [M]. Reservation charges are not counted against an account budget and appear on a separate invoice page (see 2.11) [M].

Worked example [I]: a CPM reservation at a $10 USD CPM that booked 1,000,000 impressions but delivered 900,000 is charged 900 x $10 = $9,000 USD, not $10,000 USD, since only delivered impressions are charged.

Sources: F1893, F1894, F2285, F2286, F2287, F2288, F2289, F2290, F2291, F2295

### 2.17 Google Partners

#### What the program is
The **Google Partners** program ([**Google Partner**](14-glossary.md#google-partner)) is a recognition scheme run by Google. In plain words, it is a badge and a public company profile for agencies. Precisely, the program is only for agencies and third parties that manage Google Ads accounts on behalf of customers. [M] An advertiser who runs only its own account is not the audience. The members are called Partners, and a higher level is called Premier Partners. [M]

A **manager account** is a Google Ads account that sits above client accounts and lets an agency work in many of them from one login. Google recommends that an agency enrolls its top-level manager account in the program. [M] Enrolling at the top matters because the program status then belongs to the whole agency rather than to one sub-account. [I]

Sources: F2300, F2309, F2311

#### Eligibility review and removal
Google can review whether a company really is an agency or third-party partner. If the review finds it is not, Google tells the company by email or by an in-account notice in the manager account. [M] Removal is scheduled with an advance notice window of 30 days. [M]

Steps in the removal and appeal path:
1. Google notifies the company that it does not qualify, by email or in the manager account. [M]
2. The company may submit an appeal. An appeal submitted inside the 30-day window pauses the scheduled removal and keeps the current status. [M]
3. Appeals are judged against the Google Partners Terms and Conditions. Submitting one does not guarantee approval. [M]
4. If the appeal is approved, the scheduled removal is canceled. [M]
5. If no appeal succeeds and the removal takes effect, every Google Partner or Premier Partner badge and reference must be removed by the effective removal date. [M]

What removal does not touch: a review or removal affects program participation only, not the partner's other accounts. The manager account, the linked client accounts, active campaigns and billing all stay as they are. [M] A Partners eligibility review also does not affect campaigns or billing. [M] The consequence is that a removal is a loss of the badge and profile, and not a billing or serving event. [I]

Common mistake: treating the removal date as optional for badge clean-up. The badge rules require references to be gone by that date. [M]

Sources: F2301–F2308

#### Badge usage rules
The badge is the graphic that shows Partner or Premier Partner status. Only Partners or Premier Partners may display it, and Partners must show it in their marketing materials to indicate the status they earned. [M] Not following the usage guidelines is a breach of the Google Partners Terms of Service. [M]

Where and how the badge may appear:

| Rule | Detail |
|---|---|
| Places allowed | The company's own website, or additional websites listed on the Company details page. [M] |
| Format on websites | Use the badge HTML snippet. The marketing badge image file on its own is not compliant. [M] |
| Links | A badge in online materials or emails must link to the company's public Partner company profile page. [M] |
| Resizing | Allowed only while keeping the aspect ratio and the colors. [M] |
| Spacing on a webpage | At least half the badge's height of free space on each side. [M] |
| Branding | Collateral showing the badge must include the company's own branding. [M] |
| Prominence | The badge may not be the most prominent element, and may not be larger than the company name or logos. [M] |

What is not allowed:

| Prohibited use | Detail |
|---|---|
| Imitation | The badge cannot be imitated on the company website or additional websites. [M] |
| Alteration | It cannot be removed, distorted or altered, and cannot be translated or localized into another language. [M] |
| Logos and icons | Its elements cannot be built into company logos or app or product icons. [M] |
| Products and documents | It cannot go on products or promotional items, or on invoices and similar business documents. [M] |
| Implied link to Google | It cannot imply a relationship or affiliation with Google, and cannot suggest that editorial content was written by Google or represents its views. [M] |
| Unlawful sites | It cannot appear on a website that violates any law or regulation. [M] |
| Restricted materials | It cannot appear on materials containing the content types Google lists (the list is not reproduced in the pages used here). Selling tobacco or alcohol to people under 21 is one of them. [M] |
| SEO services | SEO-service materials may show the badge only with a prominent notice that Google does not verify or endorse those services. [M] |
| Misleading display | Google may bar any display it judges misleading, defamatory, infringing, libelous, disparaging, obscene or objectionable. [M] |

Sources: F2311–F2333

#### Mentioning a brand when you are not a partner
Separately from the badge, a different help page advises that an advertiser who mentions another brand without being an official or authorized partner of that brand should consider a disclaimer on its website and ads. [M] This is advice about third-party brands in general, not about Google Partners status. [I]

Sources: F2298

### 2.18 Canceling an account

#### What cancellation is
Canceling a Google Ads account ends it as an advertising account. The platform's help pages say that after you cancel, ads may stop running within 24 hours, and you keep access to your data. [M] Cancel is different from pause: pausing campaigns stops them from accruing extra costs, but leaves the account open. [M]

Cancellation is also a recommended exit when charges cannot be explained. If you cannot reconcile charges or think they are fraudulent, Google recommends canceling the account to stop further charges. [M]

Sources: F2335, F2337, F2427, F2582

#### Who can cancel
| Your situation | What to do |
|---|---|
| Standard access | You cannot cancel yourself. Ask an admin user to cancel for you. [M] |
| Admin access | You can cancel. |
| Account managed through a manager account | Managed accounts can be canceled directly from the manager account. [M] |

To find your access level, open Access and security in the Admin menu and read the Access level column on the Users tab. [M]

Sources: F2334, F2347, F2430, F2431

#### Steps and money
1. Confirm you have admin access (see above). [M]
2. Pay any overdue balance first. An overdue balance must be paid before an account can be canceled. [M]
3. Cancel the account. Exact menu clicks are not given on the pages used here (see What is not known).
4. Expect ads to stop within 24 hours and your data to stay accessible. [M]
5. If a balance is still due at cancellation, it is charged to your payment method within 60 days. [M]

Worked example (arithmetic is mine) [I]: an account cancels on 10 March with a balance due. The charge can arrive any time up to 60 days later, so about 9 May. Keep the payment method valid until then, otherwise the debt remains unpaid.

Credit and refunds: account credit can be refunded either while the account stays active or by canceling the account. [M] After canceling, you can withdraw the refund request only before Google sends its confirmation email. [M] Practical meaning: once that email goes out, the refund request cannot be reversed. [I]

Sources: F2335, F2336, F2338, F2340, F2341, F2582

#### Cancellation tied to tax status in some countries
In Russia, changing or correcting the tax status requires closing the account and creating a new one. [M] The same applies in Ukraine. [M] In these countries a tax-status mistake therefore ends in cancellation, not an edit. [I] The pages used also say that Google Russia filed for bankruptcy in June 2022 and is no longer operational. [M]

Sources: F2339, F2342, F2438

#### A different meaning of "cancel": bulk uploads
In spreadsheet bulk uploads for budgets, "cancel" refers to a request, not the account.
- Entering TRUE in the Cancel changes column cancels a pending change request. [M]
- Entering TRUE in the Cancel column cancels a previously submitted bulk request. [M]
- To remove an approved budget that is active or starts in the future, use Delete, not Cancel. [M]
- Enter TRUE in Cancel changes or in Delete budget for a row, never both, or that row returns an error. [M]

Common mistake: using Cancel to remove a live budget, which does not do that.

Sources: F2343–F2346

## 3. Practitioner evidence

#### Account ownership when an agency sets up the account
One practitioner (a blog author, not a seller of a tool, no sample size given) argues that an advertiser should create the ad account on its own email or Google account, or get owner-level admin access right away. The platform's own page says an unlinked account keeps its history, so both statements can be true: the platform keeps the history, but a business with no user access of its own may still be unable to open the account. Billing is affected because whoever holds access controls the payment methods.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Practitioner blog (ivitskiy.com, undated) | Recommends creating the account under your own login or taking owner-level admin right away [P] | Opinion on agency and freelancer work; no sample | Consistent with official pages that say a manager link does not give administrative ownership by default [M] |
| Same blog | Says a business can lose access and history when an agency created the account in its own manager account and the relationship ends [P] | Anecdote repeated across client audits and contractor changes; no sample | Both are true in different cases: the platform says an unlinked account keeps campaign history and all features [M]; the practitioner says a business with no user access may still lose access [P] |

Sources: F938, F939, F883, F881

#### Account budgets (2.11)
One practitioner's own data shows how concentrated budgets usually are.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Independent practitioner blog, data from September 2024 to February 2025 | Median account puts 89.7% of budget on one bidding strategy; almost half put 90% or more on one [P] | Bid-strategy slice of the author's own account corpus; sample size not given | No official page covers this; official rules describe budget caps, not how advertisers split budget |

Sources: F1975

#### Account suspensions (2.13)
Two practitioner opinions on suspensions.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Independent practitioner blog (same author) | If an account is suspended, do not create a new account; appeal instead [P] | Opinion, no sample given | Agrees with the official rule that new accounts created after a suspension may also be suspended |
| Same author | A large account rebuild often resets learning because it creates new entities and statistics, causing a period of instability [P] | Observation from practice, no sample given | Partly relevant: official pages do not describe learning resets |

Sources: F2109, F2110

## 4. Field hypotheses (untested)

#### Billing setup
Video claims, quoting the platform through an AI notebook; none is confirmed by a platform page in the material found.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "GCS High Touch Billing Policy: Monthly Invoicing Transition Guide" [S] | Approval of a credit line generates a unique 12-digit payments profile ID | Apply for monthly invoicing and check Settings, Payments profile section | Consistent with the platform's statement that the ID has 12 digits; the "generated on approval" part is not stated on a platform page found |
| Same video [S] | After accepting the MSA, the Get Started button can take 24 to 48 hours to appear on the billing summary page | After accepting the MSA, note the time until the button appears | No platform page found gives this delay |
| Video "Google Ads Billing Explained" [S] | Google Ads does not accept prepaid cards | Try adding a prepaid card in your market | Platform pages found list unsupported card brands but do not mention prepaid cards |
| Video "How to set up Google Ads billing (step-by-step guide 2026)" [S] | Setup starts from the billing icon in the left menu, then billing settings | Follow the path in your account | Consistent with the platform's statement that billing settings are on the Billing tab in the left menu |

Sources: F309, F310, F311, F312, F222

#### Payment settings: AI-assistant answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor, as of December 2026 | Postpay (automatic payments) bills 30 days after the last automatic charge or when accrued spend reaches the threshold, whichever is first [A] | Open Billing > Summary and compare the Next automatic payment date with the date of your last charge | Matches the one help page that says 30 days; the pages that say first day of the month give a different rule |
| Google's AI advisor | Prepay (manual payments) deducts from the deposited balance and delivery pauses at zero until you deposit more [A] | Watch a low-balance account's delivery status | Consistent with the help pages' statements on prepay |
| Google's AI advisor | Monthly invoicing needs a business registered at least 1 year, an account in good standing 6 months, and at least $5,000 USD (or the Vietnamese Dong equivalent) per month in any 3 of the last 12 months [A] | Compare against the figures on the application page for your country | Same as the help pages; the Dong equivalent is not on the pages found |
| Google's AI advisor | In Vietnam, accounts on automatic or manual payments enter their tax code under Vietnam Tax Info in the payments profile's Payer details; accounts on monthly invoicing submit it through Google Ads support [A] | Look for the Vietnam Tax Info field in Billing settings | The monthly-invoicing half matches the help pages; the billing-settings field is not on any page found |

Sources: F570, F571, F572, F573, F574, F575, F576

#### Payment settings: video claims
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "Google Ads Billing Guide: Automatic vs. Manual vs. Invoiced" | Automatic payments charge when the account reaches a threshold or every 30 days; manual payments require prepaying and campaigns stop immediately at balance 0 [S] | Check the Summary page dates and watch what happens at zero balance | The 30-day wording matches one help page; the immediate stop is consistent with the help pages |
| Video "Google Ads Billing Explained" | With automatic payments the card is charged when the account reaches its threshold; with manual payments a late payment stops ads immediately [S] | As above | Part of this is supported by the help pages; the video's wording is stronger than the pages' |
| Video "HOW TO SET UP GOOGLE ADS BILLING (STEP-BY-STEP GUIDE 2026)" | You choose automatic or manual payments depending on eligibility and location [S] | Compare options during setup | Consistent with the help pages saying availability depends on billing country |
| Video "GCS High Touch Billing Policy: Monthly Invoicing Transition Guide" | Monthly invoicing requires a credit line approved by Google's finance team [S] | Ask your Google representative who approves the credit line | The help pages say you get a credit line after approval; they do not name the approving team |

Sources: F577, F578, F579, F580, F581, F582

#### Payment methods and billing setup (creator video claims)
These are claims from creator videos that the author checked against platform text through a notebook tool. They are things to test, not instructions.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video "GCS High Touch Billing Policy: Monthly Invoicing Transition Guide" [S] | Accounts in the high-touch program must move from credit or debit cards to monthly invoicing or direct debit [S] | Check the Billing notifications and your Google contact for a deadline | No platform page found says this; treat as unconfirmed |
| Same video [S] | Monthly invoicing can be paid by check, wire transfer or ACH (Automated Clearing House) direct debit for US-based clients with no usage fee [S] | Look at the payment options on your invoice | Partly matches the platform: monthly invoicing cannot be paid by card and checks are slower than wire [M] |
| Same video [S] | An account that does not transition by the deadline is paused until a compliant method is added [S] | Ask your Google representative for the exact deadline | Only partly supported; the deadline is not in the help pages reviewed |
| Video "Google Ads Billing Explained" [S] | Billing settings let you link a credit card, debit card or bank account [S] | Open Billing, Settings, Payment methods | Matches the platform's pages |
| Same video [S] | A backup credit card is charged automatically if the primary fails [S] | Add a backup card and read the help text next to it | Matches the platform's pages |
| Video "How to set up Google Ads billing (step-by-step guide 2026)" [S] | Methods depend on country; you choose which card or account is primary [S] | Compare the options shown for two different account countries | Matches the platform's pages |

Sources: F940, F941, F942, F943, F944, F945, F946, F870, F747

#### Invoices and statements

Two short claims come from a creator video on the monthly invoicing transition and are quoted by an assistant summary of the platform's material. They are consistent with the platform's invoicing pages in general but no help page found states them in these words.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "GCS High Touch Billing Policy: Monthly Invoicing Transition Guide" (date not given) [S] | Credit line approval requires the primary payment user to accept the online Master Service Agreement (MSA) | When applying for monthly invoicing, check whether the application flow shows an MSA and which user must accept it | Platform pages say monthly invoicing gives a line of credit but no page found names the MSA step |
| Same video [S] | Credit line applications need business registration documents, the registered legal company name, the registered corporate address and a complete account list | Compare against the document list the application form actually requests for your country | Partly consistent with the platform's business-registration documents list in 2.6; no page found lists an account list |

Sources: F1225, F1432

#### Taxes

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google "Ask Advisor" answer, Vietnam (date not given) [A] | Advertising services billed in Vietnam carry a 10% VAT | Read the VAT line of a Vietnam invoice and compare with the help page | Partly agrees: the platform's page says 10% reduced to 8% until December 31, 2026 [M] |
| Same assistant [A] | Submitting a valid tax code makes sure compliant e-invoices are generated for local corporate tax accounting | Add a tax code to the payments profile and check whether the next invoice is an e-invoice | Agrees with the platform's statement that a valid Vietnam Tax Code is required for a valid tax invoice [M] |

Sources: F1430, F1431, F1407, F1148

#### Regional billing and monthly invoicing (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer, undated [A] | For accounts in Vietnamese Dong, invoices are issued by Google Vietnam Company Limited, or by Google Asia Pacific Pte. Ltd. for certain legacy structures | Open a VND account's invoice or billing profile and read the legal entity name | Platform pages state that from April 1, 2025 Google Vietnam Company Limited issues invoices as reseller for affected Vietnam accounts [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)), and that invoicing customers in Vietnam signing up again in VND are recommended to accept a new Master Service Agreement with that company [M] ([source](https://support.google.com/google-ads/answer/16401111?hl=en)); no page seen names Google Asia Pacific Pte. Ltd. for legacy structures |
| AI assistant answer, undated [A] | Monthly invoicing is a credit line: you get a monthly invoice and pay by bank transfer or check within the agreed net payment terms | Compare with your agreement's net payment terms | Matches the help pages on payment by check or bank transfer; the "net terms" detail is not stated there |

Sources: F1545, F1782, F1531, F1710, F1739

#### Budgets and billing thresholds (2.11)
Claims from creator videos that say they quote the platform. They are claims to test, not rules.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on a 2026 pacing update; effective date given as 1 June 2026 | From 1 June 2026 budget pacing tries to spend the full monthly budget during active ad hours [S] | Compare daily spend and monthly total for the same campaign before and after that date | Google's page confirms a change from 1 June 2026: pacing tries to spend up to 30.4 times the daily budget even when an ad schedule turns off some days [M]. It does not apply to schedules that limit hours within a day [M], so "active ad hours" does not match [I]. |
| Same video | Daily budgets act as monthly goals, so unspent weekend budget can be spent on active days such as Monday [S] | On a campaign with a weekday-only schedule, check whether weekday spend exceeds the daily budget | Supported in part: official pages say spend varies by day within the monthly limit |
| Same video | The monthly cap is the daily budget times 30.4 [S] | Multiply a daily budget by 30.4 and compare with billed cost | Same as the official figure |
| Same video | On any active day, spend can be up to 2 times (200%) the daily budget [S] | Compare daily cost in the Billed cost report with the daily budget over a month | Consistent with the official example in which a $10 daily budget gives a $20 day limit |
| Creator video on billing | Standard minimum spending threshold is $500, up from $350 [S] | Check the threshold shown in the account's billing settings | No platform page found says this |
| Creator videos on billing | Established payment history can raise thresholds to $1,000 or more; thresholds rise automatically with spend [S] | Watch the threshold after a run of successful payments | Supported in part only: official pages describe payment settings but not these figures |

Sources: F1790, F1976, F1977, F1978, F1979, F1980, F1981, F1982, F2595, F2596, F2598

#### Account limits (2.12) and settings (2.15)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on high-touch billing policy | Accounts notified to move to monthly invoicing have 30 days from the notice to update their payment method [S] | Read the date and deadline in the notice you receive | Supported in part: official pages describe the transition but this exact period was not found |
| Creator video on billing setup, 2026 | Billing setup requires payment details and a billing address, plus tax information if local rules require it [S] | Follow the setup screens for a new account | Same as the official setup description |

Sources: F2045, F2276

## 5. What is not known

- No platform page found says whether a billing setup can ever be moved between payments profiles with different currencies; the only statement is that the change list shows setups with the same profile and currency.
- The several PayPal minimum prepayment figures (USD, AUD, EUR, GBP, PHP) are given on one help page without a stated rule for which applies where. The page does tie PayPal in Australia to an account with an Australian billing address and AUD or USD as the currency, and states a minimum payment of 10 EUR in its Spanish and German sections [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)).
- The length of "an extended period" without serving that causes monthly-invoicing deactivation is not published.
- The delay before the Get Started button appears after MSA acceptance is given only in a creator video.
- Whether a prepaid card is accepted is not stated on any platform page found.
- The number of times an account may switch between postpay and prepay is not published on the pages found.
- Postpay timing: a Google Ads help page states the card is charged automatically when costs reach a set amount or 30 days after the last automatic charge, whichever comes first [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)); still not known is how this relates to the "first day of the month" timing, which the platform's help pages also describe.
- Where the "only debit cards can be used" statement for prepay applies: one page says this, another says credit cards approved for international use work for both prepay and postpay, and no page reconciles them.
- The list of countries for which prepay is unavailable is only partly given (examples above); the full list is on the help page and may change.
- The maximum payment threshold, and the rule that raises it beyond the page's $500 example, are not published.
- The Vietnam Tax Info field in billing settings and the Vietnamese Dong equivalent for the spend requirement come only from an AI-assistant answer and are unverified.
- The team that approves a credit line is named only in a video.
- Which of the three ways to apply for monthly invoicing (account manager, contacting Google, application) applies to a given account is not stated.
- The postpay billing threshold amount is not stated on any page found; a help page says the system sets the amount and some users may have an option to raise their payment threshold above it, which means fewer but possibly larger charges [M] ([source](https://support.google.com/google-ads/answer/1722025?hl=en)); how the system-set amount is chosen is still not known.
- The full list of countries where card prepayment is unavailable is not given in the pages reviewed; only example countries are named.
- The pages disagree on how long a card prepayment takes (almost immediately versus up to 24 hours), on how long an authorization hold lasts (3 to 7 business days versus within a week), and on how long NetBanking takes (24 versus 48 hours). Which applies to your account is not stated.
- On the $1 one-time-card test, a help page states Google Ads may make a $1 USD test charge that reduces the payment, so a $300 USD payment charges the card $299 USD [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)); the other page's statements (not actually charged, and add $1 on top) are not reconciled by the facts checked.
- Which cards a one-time use (virtual) card may be (Visa, MasterCard or UnionPay versus UnionPay only) depends on a country table not reproduced in full.
- A help page states a valid proof of payment must show the transfer date and, if possible, all transactions for five days before and after the payment [M] ([source](https://support.google.com/google-ads/answer/1704434?hl=en)); for wire transfers it must also show a payment status confirming the transaction was already executed [M] ([source](https://support.google.com/google-ads/answer/3292269?hl=en)); the full list of required details is not given in the pages reviewed.
- The pages reviewed do not say whether a bank can be asked to lift the maximum-charges-per-period decline, or how long that period is.
- Conditions for the unused-credit transfer (available only for customers billed by Google China, Google France SARL, Google Italy, Google Korea, Google Taiwan, Google Turkey or PT Google Indonesia, and requiring proof of relation between accounts when profiles differ) are not listed in detail.
- The credit-line formula beyond the one worked example is not published, and how Google sets or raises the line is stated only as "spend levels and payment history".
- A help page states the invoice is emailed by the 5th business day of the month with payment instructions [M] ([source](https://support.google.com/google-ads/answer/2375377?hl=en)); still not known is which countries each document timing in the 2.5 timing table belongs to (5th, 7th or 15th business day; 5, 7 or 15 days for the emailed invoice), as the pages differ and do not reconcile them.
- The help page on statements says both to allow pop-ups and, in one passage, to block them. It does not say which is right for which browser.
- Several tax facts name no country: a help page states that from 1 January 2022 Personal and unregistered Individual entrepreneur customers served by Google Ireland and paying by credit card are charged 20% VAT [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)); still without a named country are a 12% VAT on the same statuses from March 1, 2023, and a 3% VAT perception on prepay payments. They are left out of the country tables.
- No page found gives the operating charge rate or the full list of countries it applies to; only an Argentina example with a 100% rate is shown.
- The France 3% Regulatory Operating Cost is dated January 1, 2027, which is after this writing; no page found says whether it has been changed since.
- The platform does not publish a single list of which countries allow invoice regeneration after a PO change beyond the examples given (Mexico, Argentina, Brazil, Italy, Indonesia, India).
- Items waiting for verification: whether the transition rules for rebilling after an agency transfer treat invoices dated exactly on the transfer date as eligible; the pages say only "dated after the transfer date".
- No page found says what the operating charge or surcharge rates will be after the last published month (Argentina 1% for 01/2026, Nigeria 1% for January 2026); both can change monthly.
- The new Italian regulatory operating cost after the 2.5% rate ends on 1 January 2027 is not stated; the CIBS tax rate in Brazil is not stated.
- Refund timing figures conflict across page versions (about 2 weeks plus bank time, 4 weeks, 6 weeks, 60 days, 4 to 12 weeks); a help page states a refund after cancelation typically takes 4-12 weeks, including bank processing time, and goes to the original payment method [M] ([source](https://support.google.com/google-ads/answer/2424604?hl=en)); which figure applies to other payment methods or situations is not known.
- The countries where money transfer is closed to new accounts are not named.
- The minimum prepayment and payment thresholds are not published in general; they depend on country and currency.
- A help page states that on any single day actual spend can exceed the average daily budget by up to 2 times, called overdelivery [M] ([source](https://support.google.com/google-ads/answer/1704424?hl=en)); the pacing change of 1 June 2026 for campaigns whose ad schedule turns off days is published [M] ([source](https://support.google.com/google-ads/answer/16913225?hl=en)).
- No platform page found gives payment threshold amounts or how they rise.
- No page found states the exact period for the high-touch monthly invoicing transition notice.
- The list of evidence Google asks for when you report a compromised account, and the short list of allowed actions' full text, are referred to but not given in the sources reviewed.
- No page found states how long a daily spending limit lasts beyond "about 8 weeks in some cases".
- The pages used give no click-by-click path for canceling an account, and do not say whether a canceled account can be reopened.
- A help page states a company becomes a Premier Partner by meeting the Partner requirements and being in the top 3% of participating companies in its country, determined annually [M] ([source](https://support.google.com/google-ads/answer/9702452?hl=en)); still not known is how Google chooses which companies to review for eligibility, or the full list of content types barred from showing the badge.
- A help page states refundable credit left in a canceled Google Ads account is refunded within 4-12 weeks [M] ([source](https://support.google.com/google-ads/answer/7619129?hl=en)); what happens to a refund of account credit after the confirmation email, beyond that the request can no longer be canceled, is not stated in the pages used.

## 6. Check yourself

1. A new advertiser sets up an Individual-type payments profile and later wants to add a second user. What problem can this cause, and why does the account type matter at sign-up?
   **Answer:** An Individual-type profile can have only one Admin at a time, and an Individual-registered account cannot add or remove users. The type also affects taxes and verification, so it should be chosen correctly at the start.
2. What is the difference between postpay and prepay when the money runs out or is not collected?
   **Answer:** With postpay, ads run first and Google charges your method afterwards, so delivery is not stopped by a balance running out. With prepay, ads draw down money you added first and stop when the balance is used up.
3. An advertiser pays a monthly invoice by bank transfer but does not quote any invoice number. What is likely to happen?
   **Answer:** Without invoice numbers the payment may be applied to the oldest outstanding charges, because incoming payments follow FIFO by default. Quote the Google invoice number (not the local tax invoice number) and any credit memo numbers.
4. An advertiser spent $6,000, $2,000, $5,500, $1,000 and $5,000 in five of the last twelve months. Do they meet the spend test for monthly invoicing, and does meeting it guarantee the setting?
   **Answer:** Three months are at or above $5,000, which meets the test of at least $5,000 a month in any 3 of the last 12 months. The setting is still only for businesses that meet the requirements and are approved.
5. An account has an account budget of $10,000 for 1 to 30 June and three campaigns with a $100 average daily budget each. What actually paces the spend, and when would the account budget stop ads?
   **Answer:** The campaigns' average daily budgets pace spend, at roughly $300 a day. The account budget stops everything only if total cost reaches $10,000 first, which would take about 33 days, so the end date would normally come first. Account budgets exist only under monthly invoicing.
6. A card payment is declined. What happens to the ads, and what is the role of the backup method?
   **Answer:** Ads may stop running until a payment goes through. The backup method is charged only if the primary is declined; if both fail, ads may stop until a payment succeeds. Google stops because it has shown ads whose cost it has not collected.
7. A suspended account has an unpaid balance. What can the owner still do, and how do appeals work?
   **Answer:** The account is read-only apart from a short list of actions, including making a payment, adding a payment method, downloading tax documents, claiming refunds and appealing. An account may have at most 3 appeals per week and cannot file a new one while another is in review. If the cause was an outstanding balance, clearing it leads to review and reactivation in 24 to 48 hours.
8. Why should an advertiser avoid asking their bank to reverse a Google Ads charge they actually owe?
   **Answer:** A chargeback request, including reversing a charge paid against a legitimate balance, can get the account suspended.
9. Campaign budgets were raised but spend stays low and the owner received an in-account notice about unusual activity. What is the likely cause?
   **Answer:** Google may have applied a temporary daily spending limit after detecting unusual or suspicious activity. It overrides campaign budgets, so raising them does not help; it is removed once the account is confirmed safe.
10. Who is the Google Partners program for, and where should an agency enroll?
    **Answer:** It is only for agencies and third parties managing Google Ads accounts for customers, not for an advertiser running its own account. Google recommends enrolling the agency's top-level manager account, so the status belongs to the whole agency.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account, campaign and money vocabulary that billing builds on.
- [01 — System model](01-system-model.md): ads only serve when delivery and payment both work, so a billing stop is a delivery stop.
- [04 — Bidding and budget](04-bidding-budget.md): campaign budgets set daily pacing; account budgets and billing thresholds sit above them.
- [13 — Policy and privacy](13-policy-privacy.md): policy violations and verification are a separate route to suspension, and appeals follow the rules there.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-16 | Added the June 2026 rule for ad schedules that turn off whole days beside the monthly ceiling | 2.11 |
| 2026-12-16 | Said no platform page describes the June 2026 budget pacing change. Google's page does, for ad schedules that turn off days | 4, 5 |
