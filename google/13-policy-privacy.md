# 13 — Policy and privacy

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (5 statements that said something was not known corrected from platform pages)

**Where this sits:** This module covers the rules around the ads you build in the earlier modules: what Google lets you run, who it lets you be, and what data and options you keep once privacy and consent rules apply. It feeds straight into diagnosing why an ad or audience is not delivering.
**Read first:** [02 — Signals](02-signals.md), [05 — Audiences](05-audiences.md), [06 — Creative](06-creative.md)
**After this you can:**
- Read an ad's status label and say whether a policy, a setup problem or a targeting limit is stopping it.
- Fix a disapproved ad and appeal it without wasting your limited appeals.
- Explain what advertiser verification unlocks and what an unverified account loses.
- Name which targeting and customer-data options are removed in sensitive categories and in housing, employment and credit ads.
- Say what consent signals EEA and UK traffic needs, and what the US state privacy setting changes.

## 1. The idea in plain words

Imagine you open a shop on a very busy street. Before the sign goes up, an inspector reads it. Most signs pass within a day and the shop opens. A few are turned down, and the inspector tells you which line broke the rules. You change the line, send it back, and it is read again. If you think the inspector was wrong, you can ask for a second look, but only a few times, and not ten times in a row.

Now picture that the inspector also asks who you are. Not every shop gets asked, but if you want your real name and logo on the sign, if you want a ceiling on your spending lifted, or if you sell something sensitive, you hand over documents that show your legal name. Until you do, your sign shows a blank placeholder where your name should be.

Then comes the part that surprises many beginners: the rules are not only about the words on the sign. They are also about who you are allowed to point it at. Some topics, such as health, money trouble or housing, are treated as private. For those, Google takes away tools that would let you pick people by age, gender or small areas, or by lists you built yourself. Children are never shown personalized ads. And in Europe, the UK and a few US states, what you can do with a visitor's data depends on what that person agreed to and on the signal your website passes along.

This matters because a policy problem looks like a performance problem. An ad that is waiting for review gets no impressions. A customer list that is too small never serves. A conversion that the visitor did not consent to is never recorded, so a campaign that learns from conversions has less to learn from. Learning to read these rules means you spend time fixing the real cause instead of changing bids, budgets or creative that were never the problem.

One more habit to start now: the rules differ by country, and a status of "Eligible" does not mean the ad can run everywhere. You check them for every place you target.

### Key terms used in this module

- [**policy**](14-glossary.md#policy): a written rule about what an ad, its landing page and the advertiser behind it may or may not do on Google's network; Google checks every ad against these rules before and after it shows. [M]
- [**disapproval**](14-glossary.md#disapproval): Google's decision that an ad breaks a policy; a disapproved ad receives no impressions. [M]
- [**appeal**](14-glossary.md#appeal): a request that Google review a policy decision again, because you fixed the problem or believe Google erred; each ad can be appealed at most 3 times. [M]
- [**advertiser verification**](14-glossary.md#advertiser-verification): a program in which Google checks who an advertiser is, using identity or business documents, so viewers can be told who paid for an ad. [M]
- [**personalized advertising**](14-glossary.md#personalized-advertising): showing an ad because of data about the person (pages visited, an uploaded customer list, inferred interests) and not only because of the page or search they are on now. [I]
- [**remarketing**](14-glossary.md#remarketing): showing ads to people who earlier visited your website or used your app. [I]
- [**sensitive category**](14-glossary.md#sensitive-category): a topic where using personal data to target a person could reveal or exploit something private; in these, advertiser-curated audiences are not allowed. [I]
- [**Customer Match policy**](14-glossary.md#customer-match-policy): the rules for uploading your own customer list (emails, phones, addresses, device IDs) so Google can match it to accounts; it covers who may use it, what data is allowed, file format and how long a list lives. [I]
- [**data segment**](14-glossary.md#data-segment): a list of people built from your website or app visits and custom parameters. [I]
- [**EU user consent policy**](14-glossary.md#eu-user-consent-policy): Google's rule that advertisers must get legally valid consent from users in the EEA and the UK before cookies, local storage or personal data are used for advertising, and must pass the choice to Google. [I]
- [**consent mode**](14-glossary.md#consent-mode): one of the two ways (the other is the TCF) to send Google the user's consent signals; with Advanced consent mode, `ad_storage` is set to denied by default for the EEA and UK. [M]
- [**TCF**](14-glossary.md#tcf): the IAB Transparency and Consent Framework, an industry standard for recording consent by numbered purpose; Purpose 7 (measure ad performance) is required for Google Ads to record any conversion. [M]
- [**restricted data processing**](14-glossary.md#restricted-data-processing): a setting for US state privacy laws that makes Google limit how it uses certain unique identifiers from the point it is enabled; users are no longer added to remarketing lists. [M]
- [**Eligible (limited)**](14-glossary.md#eligible-limited): an ad status meaning policies stop the ad from showing in certain locations, to certain ages or on certain devices. [M]
- [**Policy manager**](14-glossary.md#policy-manager): the account area, under Troubleshooting, that lists policy issues and holds appeal history. [M]
- [**AI label**](14-glossary.md#ai-label): a visible statement that an ad's creative was made or edited with AI, required in several regions; the setting alone does not guarantee legal compliance. [M]

## 2. Mechanics

### 2.1 Policy overview

#### What a policy is and why it exists
A [**policy**](14-glossary.md#policy) is a written rule that says what an ad, its landing page (the page a person reaches after clicking) and the advertiser behind it may or may not do on Google's advertising network. Google Ads checks every ad against these rules before and after it shows, and it uses the result to decide whether the ad runs, runs only in some places, or does not run at all. [M] Advertisers stay responsible for following the law and Google's advertising policies in every location where their ads show, so a policy that does not apply in one country still has to be checked for each country you target. [M]

Two practical points about the rules themselves:
- The English version of the Advertising Policies Help Center is the official version that Google uses to enforce the rules. Translated help pages are for reading convenience. [M]
- Display & Video 360 (Google's separate buying platform for large advertisers) users must follow the same Google Ads policies. [M]

#### The four broad policy areas and what each tier means
Google groups its policies into four broad areas. [M] The help pages describe two of them in detail, and they are the two that decide most day-to-day outcomes. The material available here does not name the other two, so they are not described in this module.

| Area | Plain meaning | What happens to an ad | Examples the help pages give |
|---|---|---|---|
| Prohibited content | Things that cannot be advertised on the Google Network at all [M] | The ad is disapproved and does not serve [M] | Promoting self-harm or violence against people or animals [M] |
| Restricted content and features | Things you can advertise only with limitations [M] | May show only in some locations, to some users, or after the advertiser meets extra requirements [M] | Alcohol, gambling, healthcare products [M] |

Restricted promotions do not have to show to every user or place, and advertisers may need to complete additional steps before the ads become eligible. [M]

Examples of how restrictions are written:
- Alcohol: allowed only if the ad follows the alcohol policy, does not target minors, and targets only countries that are explicitly allowed to show alcohol ads. [M]
- Gambling: allowed only when the advertiser holds the proper Google Ads certification and follows the policy. The ad must target approved countries, the landing page must carry responsible-gambling information, and minors may never be targeted. [M]
- Healthcare: restricted items include clinical trial recruitment, HIV home tests, addiction services and prescription drug services. For most healthcare policies the ad is labeled Eligible (limited) and can run in allowed locations if the campaign targets allowed locations and the domain is properly certified. [M]
- Dating and companionship: allowed only if the ad follows the policy, does not allow users under 18, and the advertiser is certified by Google. [M]
- Sexual content: the sexual-content pages list restricted examples such as condoms promoted for enhancing sexual pleasure, erotic dancing (lap dancing, pole dancing, burlesque, striptease), sexualized touching of intimate body parts, and sexy dancing in private places such as a bedroom or while undressed. [M] "Strongly restricted" ads are not shown at all in some countries, and where they do show they appear only for searches considered sexual in nature. [M]
- Trademarks: the trademark policy applies only after a trademark owner has sent Google a valid complaint. [M] Using a trademark in an ad from a direct competitor is restricted, and so is using it in a confusing, deceptive or misleading way. [M] Using a trademark as a keyword, or in the second-level domain of the display URL (the part just before ".com"), is not restricted. [M] A landing page that sells trademarked products is not restricted only if it clearly lets the buyer purchase them and shows commercial information such as rates or prices. [M] The ad and landing page must also make clear whether the advertiser is a reseller or an informational site. [M]

Misrepresentation is a separate family of prohibited behaviour. The help pages name these examples:
- hiding how, what and when users will be charged [M]
- offers that are not actually available, and misleading or unrealistic claims about weight loss or financial gain [M]
- enticing users to give money or information under false or unclear pretenses [M]
- a false or intentionally vague identity, business name or contact information [M]
- false claims about accreditation, membership, insurance or licensing status [M]

Advertisers also may not try to trick or get around Google's ad review processes through their ads, content or destinations. [M] Separately, Google may limit or stop ads from businesses that pose an unreasonable risk to user safety or experience, even when those ads meet every other policy. [M]

#### How the system enforces policies, and the strike system
Enforcement combines Google AI with human review. Policy enforcement uses Google AI, and more complex or severe cases are often reviewed by trained human experts. [M] Google detects and removes violating ads and accounts with a combination of AI and human evaluation. [M] Google may also prioritize some reviews, or temporarily restrict ad serving, to keep the system stable and policies followed. [M] Google Ads may review your business for policy compliance at any time. [M] Google gives information about its decision for any policy-violation enforcement action. [M]

The escalation ladder, from mild to severe:
1. **Disapproval.** A violating ad is disapproved, so it does not serve. [M]
2. **Strikes.** Google applies a strike system to advertisers who repeatedly violate policies. [M] A Google Ads account receives a maximum of 3 strikes per policy for repeat violations. [M]
3. **Suspension.** Google may suspend an account for repeat or egregious violations. [M] When it detects an egregious violation it suspends the account immediately, without warning. [M] A suspension stops all ads in the account, and Google stops accepting your advertising unless the suspension is successfully appealed. [M] Related accounts, such as those using the same payment method, are also suspended, and new accounts opened afterwards are suspended automatically. [M]

The help pages do not say in the material available here what each strike changes (for example how long a strike lasts), so this module does not describe those details.

Practical rule that appears repeatedly: if you cannot or choose not to fix a violation, remove the ad. Leaving a violating ad in the account helps prevent nothing, while removing it helps prevent a later suspension for repeated violations. [M]

#### Ad status labels
The Status column in the Google Ads interface turns the review result into a label. The labels below are the ones that matter for policy:

| Label | Meaning | Source of the rule |
|---|---|---|
| Approved / Eligible | The ad complies with policies and can run. To be eligible for Approved, ads or products must comply. Additional reviews may still happen after approval. [M] | review result |
| Eligible (limited) | Policies prevent the ad or product from showing in certain locations, to certain ages, or on certain devices. [M] Limits can also depend on whether the advertiser is eligible for a restricted product or service. [M] | restricted content |
| Eligible (limited all locations) | Policies such as Alcohol or Gambling prevent the ad from showing in some of the targeted locations. [M] | restricted content |
| Disapproved | The ad violates policy and does not show. [M] | prohibited or unmet restricted rules |
| Not eligible | The ad is not serving because its campaign or ad group is paused, removed, ended, pending or incomplete. This is a status about setup, not a policy ruling. [M] | account setup |
| Incomplete | Required parts such as keywords or ads are missing, so the ads are not running. [M] | account setup |

A policy label does not block serving in countries or regions where that policy does not apply. [M] This is why one ad can be Eligible (limited) in a country that restricts it and still run normally in a country that has no such rule. [I]

#### Other places where policy compliance changes what an account can do
Policy history is used as a trust signal outside ad review:
- Spending limits. Keeping payments successful and on time, and keeping ads policy-compliant, helps the account build trust and can raise spending limits over time. [M] Running ads that follow policy helps lift a spending limit. [M]
- HTML5 ads. A good history of policy compliance is required for HTML5 ad access. [M] Approval may also depend on a good payment history. [M]
- Call ads and call assets. In sensitive verticals such as remote technical support, delivery can be restricted. [M] Call ads targeting keywords judged high risk for abuse, such as "Medicare Support Number", can also have restricted delivery. [M]
- Automated flags. Keeping the website and keywords free of prohibited phrases such as "emergency" or "lockout" avoids automated flags. [M] (This line comes from the Advanced Verification help page, so it applies mainly to the verticals described in section 2.3.)
- Tags. Google Ads tags may not be placed on pages related to policy-restricted offers. [M]
- Personalized ads. Privacy rules, a turned-off ads-personalization setting and under-18 policies can block personalized ads for some user groups even when those people are in a targeted audience. [M] Section 2.4 explains this in detail.

Sources: F12, F13, F14, F26, F40, F41, F46, F48, F51, F52, F54–F58, F59, F60–F70, F72–F75, F76, F77, F78, F79, F80, F82, F83, F84–F86, F87–F91, F98, F101, F102, F107, F108, F116, F185, F187, F376, F386, F433, F7–F10, F45, F53, F99, F17, F11

### 2.2 Ad review and disapprovals

#### How review works
Ad review is the automatic check that decides whether an ad or asset (a single reusable piece such as a headline, image or logo) follows policy. It starts automatically after you create or edit an ad or asset. [M] The sequence is:
1. You create or edit the ad. Review starts. [M]
2. If the ad passes, it gets the Eligible status and starts to run. [M]
3. If it violates a policy, it gets the **Disapproved** status and cannot show anywhere. [M] A [**disapproval**](14-glossary.md#disapproval) is Google's decision that an ad breaks a policy, and a disapproved ad receives no impressions. [M]
4. Even an approved ad can be re-reviewed later. [M] While under re-review it does not serve. [M] "Under re-review" is a temporary status, not a policy decision, and cannot be appealed in the account. [M] If the re-review ends in a disapproval or suspension, that outcome can be appealed. [M]

A saved text ad is reviewed for content and formatting before it shows. [M] Saving an edited text ad creates a new version that is sent for review. [M] Editing a disapproved ad sends it back for review. [M]

#### How long review takes
The help pages give several figures, and they apply to slightly different situations, so use them together:

| Situation | Time stated | Action stated |
|---|---|---|
| Most ads | Reviewed within one business day [M] | |
| Ad and asset policy review | Typically 1 to 2 business days, can take longer [M] | Contact Google Ads if an ad has been under review for more than 2 business days [M] |
| Most ad and asset reviews | Within one business day; complex reviews can take longer [M] | |
| Demand Gen and Discovery campaigns | Standard reviews can take 3 to 5 business days; some complex formats up to 7 business days [M] | |
| Ad under re-review | Serving paused until the re-review completes, typically within 48 hours [M] | |
| Ad under review for more than 2 full business days | | Check its status [M] |
| Ad under review for more than a week | | Contact Google Ads support [M] |
| Under review for 7 full business days | | A minor one-time edit can re-trigger the review queue [M] |
| Newly enabled dynamic-ads campaign with an unreviewed feed | Feed review can take up to 3 days [M] | |
| Uploaded business name or logo assets | Up to 2 business days [M] | |
| Product review request in the Things to Do Center | Completed by support within 3 business days [M] | |

The pages do not say why the contact threshold is 2 business days on one page and a week on another. Treat the 2-day mark as the point to check and the one-week mark as the point to contact support. [I]

Things that slow review down or restart it:
- Making several changes during a review can restart the review process. [M]
- Do not change budgets, bid strategies or ad text while an ad is Under review, because any change resets the review clock. [M]
- Each change to an asset group (a Performance Max bundle of assets) triggers a review, and a modified asset group does not serve until it has been re-reviewed. [M]
- While an ad is under review, the account must be enabled, have a positive balance and have no pending Financial or Identity verifications. [M]
- Creatives for reservation campaigns should be uploaded at least 2 business days before the campaign so there is time for approval. [M]

#### Where to see the problem
Several screens show why an ad is not running:
- Hover over the Status column. For a Disapproved or Eligible (limited) status the hover text shows the specific policy issues and the reason, and the "Read the policy" link explains how to fix it. [M]
- Policy manager holds the full list. In the account menu, open the Troubleshooting drop-down to reach it. [M]
- Adding the Policy details column to the Ads or Assets statistics table shows how a policy affects an ad or asset. [M]
- To see the review status of each asset in a Performance Max asset group, select View asset details on the Asset groups page. [M]
- Advertisers using Smart Mode should switch to Expert Mode to see full policy information. Campaigns created in Google Ads Editor, the mobile app or a third-party product need the Google Ads web interface to see full policy information. [M]
- A landing page that is disapproved for destination reasons must also meet the Destination requirements. [M]

Common reasons an ad does not run that are not policy issues: the ad group or its parent campaign was paused or removed, funds ran out, or the ads were not scheduled to run. [M]

#### Fixing a disapproved ad
Fixing means changing the ad or its destination so it complies. After you fix it, review is automatic and the result appears in the Status column or in Policy manager. [M]
1. Hover over the ad or asset in Google Ads and select Edit. [M]
2. Change the part named in the policy reason. Asset-level problems such as punctuation, spacing or image quality are fixed in Policy manager, which triggers a new review. [M]
3. Save. The edited ad goes back for review. [M]

Typical content rules behind common disapprovals (all as stated on the help pages):
- Image ads may not contain images that resemble site warnings or error messages, and an image may not appear in more than one ad. [M]
- Images are disapproved if the word "Download" or "Install" is superimposed on them. [M]
- If an image cannot be edited to meet the requirement, upload a different image that complies. [M]
- AI labels do not count as a violation of the policy on text overlays and watermarks. [M]
- All submitted ad fields must represent the same advertiser and be relevant to the promoted product, and all information must be accurate and describe what is advertised. [M]
- Ads written in a language not supported for ad language targeting are disapproved. [M]
- Video assets must be uploaded directly to YouTube to be eligible for selection. [M]
- Ads may not collect or contain personally identifiable information (PII) unless they use a Google ad format designed for that purpose. [M]
- The long headline or tagline is limited to 70 characters and must follow text ad policies. [M]
- A business name or logo asset can be disapproved if it is not relevant or distinguishing enough. Common reasons are a name that does not match the verified legal name or domain name, or a name longer than 25 characters. [M] A disapproved business name or logo does not stop the ad from serving: the placeholder logo and display URL show instead. [M]
- HTML5 ads: the uploaded .ZIP must be 600 KB or smaller, only Google Fonts and Google-hosted jQuery may be referenced from outside the .ZIP, and files from DCLK Studio are not accepted (DCLK should be trafficked through third-party ad serving). [M] A ZIP upload is rejected when the ad sits in a campaign linked to a feed. [M] The "Invalid Fourth Party Call" error is fixed by removing invalid empty video tags. [M]
- For landing pages, your robots.txt file must allow Google's AdsBot crawler to crawl the page, and the page must not return an HTTP error to AdsBot. [M] The landing page test (a tool that checks the page loads) does not check for policy violations. [M]
- Click destination URLs must link directly to the final landing page. [M] Firebase dynamic links and third-party attribution links such as Branch or AppsFlyer are not supported because they rely on redirects. [M] Custom-scheme deep links are not supported for App Connect. [M]

#### Appealing a decision
An [**appeal**](14-glossary.md#appeal) is a request that Google review a policy decision again. You can appeal if you fixed the ad and its destination, or if you believe Google made an error. [M] The appeal links work only when you are signed into your Google Ads account. [M]

Steps in the interface:
1. Open Campaigns or Assets in the Campaigns menu and find the disapproved ad (or use Policy manager). [M]
2. Select Appeal. If the Appeal link is missing, make and save a minor edit to each ad to trigger a review. [M]
3. Under Reason for appealing, choose either Dispute decision (you think Google was wrong) or Made changes to comply with policy (you fixed it). [M]
4. Under Appeal the following, select which ads to appeal. [M]
5. Submit, then check the status in Policy manager. [M]

Rules and limits, as of December 2026:
- Each ad can be appealed at most 3 times. After 3 unsuccessful appeals, further appeals for that ad require contacting customer support. [M]
- Wait at least 24 hours between appeals for the same ads or campaigns, to avoid being marked as a duplicate. After a duplicate result, wait at least 24 hours before submitting more. [M]
- Appealing every ad in the account at once can make review take longer. [M]
- If an appeal fails or is marked duplicate after you fixed the issue, do not keep resubmitting. Make a minor edit to the ad text or final URL and save, which forces a new crawl. [M]
- In-account appeals are available for most ad formats and policies. For unsupported formats and policies, contact Google Ads support about disapproved ads and policy questions. [M]
- From 21 July 2026, in-account appeals are no longer available for policy decisions older than 6 months. Contact Google Ads support for those. [M]
- A disapproved business location shows Not eligible, and hovering over its status shows the details and an appeal option. [M]
- Masthead ads (reserved top-of-YouTube placements) with violations can be submitted using the Appeal for policy exemption checkbox. [M]
- A wrongly disapproved ad for Health in personalized advertising can be appealed from Tools, Troubleshooting, Policy Manager. [M]
- An ad or product wrongly given a policy label can be appealed through the steps for incorrectly labeled ads. [M]
- Trademark: if you create new violating ads after submitting a trademark appeal, existing restrictions generally stay in place regardless of later changes. If other ads in the account do not violate the trademark policy, submit an appeal to lift the restrictions on them. [M]

Reading appeal results in Policy manager (Appeal history tab):

| Field | Value | Meaning |
|---|---|---|
| Status | In progress | The appeal is under review; check back after 24 hours [M] |
| Status | Complete | The review has finished [M] |
| Result | Successful | The ads in the appeal are no longer restricted by the appealed decision [M] |
| Result | Partially successful | At least one ad had the decision removed [M] |
| Result | Failed | None of the appealed ads can run; fix ads and landing pages before appealing again [M] |
| Result | Duplicate | Appeal marked as repeat; wait 24 hours [M] |
| Result | Error: Try again | Resubmit; contact support if errors continue [M] |

The Results column shows how many ads had their policy status updated after review. [M]

Some restricted services need an application before they can run in a country. Ads for a restricted service that target locations where the advertiser has not applied are Disapproved until the application is made. [M]

#### Special legal cases
Disapprovals under Google's legal removals policy produce a notification. [M] To resubmit ads disapproved for copyright claims under the US DMCA (Digital Millennium Copyright Act), you must file a DMCA-compliant counter-notification, and resubmitting without a valid one can lead to account termination. [M] Third-party court orders go through the Report Content for Legal Reasons form, but court orders directed at Google itself must not be sent through that form. [M]

Sources: F5, F17, F33, F35, F36, F43, F44, F53, F80, F81, F99, F100, F105, F106, F120, F122–F142, F154–F158, F162–F171, F173–F178, F179, F185, F186, F188–F194, F195–F204, F212–F214, F216–F244, F248, F254, F269, F322, F361, F381–F384, F451, F243

### 2.3 Advertiser verification

#### What it is and why Google requires it
[**Advertiser verification**](14-glossary.md#advertiser-verification) is a program in which Google checks who an advertiser is, so that people who see an ad can be told who paid for it and so that Google can stop anonymous or deceptive advertisers. Google requires advertiser verification, and it can include one or more tasks. [M] Google says it will require advertisers to complete the program, and it is required for certain features. [M] Completing it requires basic business and identity information, plus official documents showing the legal name and address, or supporting business documents if required. [M]

What it unlocks or protects:
- Business information assets (a verified business name and logo shown with the ad). [M]
- Message assets and some creator-related tools. [M]
- Lifting a daily spending limit. [M]
- Getting a paused campaign running again. [M]
- Political and election ads, which must be verified under Election Ads verification or Advertiser Identity verification to be eligible. [M]

#### Steps to complete it
1. In Google Ads go to Admin, then the Policy drop-down, then Account. The page formerly called Advertiser verification is now called Account. [M]
2. Find the verification task and select Start task. [M]
3. Provide the requested business or identity information and documents. [M]
4. Wait. After documents are submitted, the status can take 5 to 7 business days to update. [M]
5. Check the deadline for completing verification in the in-account notification or on the Account page under Admin. [M]

The verified advertiser name appears on the Account page. [M] Each document must show the same name. [M]

#### Account type decides which documents are asked for
The account type (individual or organization) and its information must be accurate for tax purposes and for advertiser verification. [M]

| Account type | Documents that may be asked for |
|---|---|
| Individual | A government-issued personal ID [M] |
| Organization | Business registration documents, based on the country's requirements [M] |

Other facts about account type:
- An account registered as an individual cannot add, remove or change payments users or permissions unless the user is the payments profile primary contact. [M]
- After an account type change, advertiser verification must be completed again even if it was done before. [M]
- On postpay (billing after spending), the payment threshold may change after an account type change. [M]

#### What changes if you are not verified
- A daily spending limit can be applied while the account is pending advertiser verification. If asked, completing verification is essential to lift the limit, and payments must also succeed on time. After verification and resolving account issues, the limit may be removed within one business day. [M]
- A paused campaign can start running again once you complete verification or link the account to a Manager Account (MCC) that has a history of policy compliance. [M]
- Without completed verification, a placeholder globe icon is shown beside the display URL instead of your business name and logo. [M]
- Features with verification as a requirement are locked: message assets require the program to be completed, and the WhatsApp or SMS number used must be an active WhatsApp Business or SMS number. [M] The Contact and Send an inquiry features for creator partnerships are limited to advertisers who meet all listed criteria: assignment to Large Customer Sales or Google Customer Solutions, completed verification, and no restricted or prohibited content. [M] Advanced Management tab features have the same requirements plus operation outside sensitive advertising verticals. [M]

#### Security review (standard security review)
Separate from advertiser verification, Google can run a standard security review on an account. It can be triggered when the account has no history of policy compliance, has been inactive for a period, or has unconfirmed users or domains. [M] During the review, campaigns may stop or get a temporary daily spending cap, which lifts automatically when the checks are completed. [M] The account shows no notification about the review. [M] If the steps to clear a security hold fail, you can try linking the account to a Manager Account with a history of policy compliance. [M] Keeping payments on time and ads compliant helps the account build trust and can raise spending limits over time. [M]

#### Business information assets and brand verification
Business information assets are the business name and logo that Google shows with your ad. They exist so a viewer sees a verified identity rather than an anonymous URL.

Requirements:
- The account needs search spend in the last 28 days and completed advertiser verification. [M] Advertisers who complete verification are automatically eligible. [M]
- The business name must match the verified domain name or the verified legal name exactly; otherwise the asset is not approved. [M] It must not exceed 25 characters and must be prominently shown on the landing page. [M]
- Eligibility does not guarantee serving. Business information assets may not serve even after verification, and the advertiser cannot change their serving status. [M] When they do not show, the ad shows the display URL and a globe icon. [M]
- Review of uploaded assets can take up to 2 business days. [M]

Where the assets can be set:

| Campaign type | Account level | Campaign level |
|---|---|---|
| Search | One business name and one logo [M] | One business name and one logo per campaign [M] |
| Standard Shopping | Yes [M] | Not supported currently [M] |

Google recommends one business name and one logo for each domain across all campaigns and accounts. [M] For Standard Shopping logos, the recommended upload size is 1200 x 1200 and the minimum is 128 x 128. [M] High-resolution shopping logos are automatically scaled down to a favicon (the small browser-tab icon) next to the merchant name. [M]

Serving order and automation:
- Advertiser-provided business information assets are served before automatically created or dynamic ones. [M]
- A dynamic business name is shown only when you have not uploaded your own, and it is available in English, French, Japanese and German with Search campaigns. [M]
- You can opt out of dynamic business information assets by turning off the account-level automated assets setting. [M]
- Removing the assets does not stop ads serving. The placeholder globe icon and display URL show when no other eligible assets remain. [M]
- Google may show a dynamic business logo instead of the uploaded one if it is expected to boost performance more. [M]

**Brand verification** lets you use a name or logo that is not simply your verified domain or legal name:
- It can be used for a different name or logo only if you own an active trademark registration for it, and also when the name or logo is a sub-domain of the verified domain or legal name. [M] An advertiser with an active trademark for the business name (for example a trading name, shortened name or sub-brand) can apply. [M]
- Prerequisites: the account must first complete advertiser verification; the trademark must be active and registered in at least one country, accurately represent the asset, and be owned by the legal name verified in advertiser verification. [M]
- Steps: first create a business name asset that is disapproved for "Business name not relevant"; then select Fix on the disapproved asset, select Verify, and enter the trademark registration number and country of registration. [M]
- Requests are typically reviewed within 3 days, and a verified asset is automatically enabled to serve. [M]
- If the verified legal name is wrong, you may need to reset advertiser verification in billing settings and resubmit documents with the correct name. [M]

#### Payment and identity verification
Google may ask you to verify your identity and payment method ownership after you set up billing or change the primary payment method, when you make a one-time payment, when you access specific content, or when you complete a transaction. [M] Each payment method on the account may need to be verified. [M]

Ways to verify a payment method: request a verification code, or make a payment. [M]
- Code method: open the task to confirm the payment method and select Start task. The code is the last 6 digits of the Google charge on your bank account. [M]
- Email method: the email comes from noreply-payments@google.com with the subject "Verify your payment method". It also goes to the sign-up email address and, for accounts under a Manager account, to relevant admins. Select Verify now and sign in with the sign-up email. [M]
- During sign-up you get a verification message after entering billing information if verification is needed. [M]
- Google may also ask for legal name, the name on the Payments profile, address, date of birth, and images of a government ID and the payment method. [M] Each uploaded image must show only a document and all 4 corners of the full document. [M]
- The account may be paused until you confirm the payment method or make a payment. The payment is either an outstanding balance or a system-set amount in the account currency. [M]
- Verification can take up to 5 business days after you submit documents. [M]

#### Payer name and what viewers see
The payer name is the paying entity shown in ad information. New accounts show the payment profile name unless the advertiser changes it during verification. [M] From June 2025, advertisers can change and display their payer name under Admin, Policy, Account. [M] Once edited, the edited name replaces the payment profile name. [M] For verified agency accounts the client payment profile name is shown as the paying entity if it differs from the verified client name, unless changed. [M] An Election Ads verified advertiser who wants to change the payer name must complete identity verification again. [M] Verified election advertisers get extra disclosures, including when they flag synthetic or digitally altered content, and Google may have to disclose more advertiser and campaign information depending on the country. [M] Viewers reach the information on search ads from the 3-dot icon on desktop or the info icon on mobile, and on display ads usually through "Why this ad?" reached from the AdChoices icon. [M]

#### Advanced Verification for certain services
Advanced Verification is a stricter, separate check for advertisers in certain service verticals. Google Ads and Local Services advertisers in those verticals must complete it. [M] In the examples given, it is required for locksmith services in the United States and Canada and for garage door services in the United States, and these businesses must pass it to serve in Local Services. [M] Until it is completed, advertisers required to verify cannot have ads shown on related searches. [M] A Business Profile verification does not replace it. [M]

What the check consists of: an account review, public data checks such as state registrations and licenses, and Google video interviews. [M] Advertisers must agree to a recorded video interview. [M]

Typical timeline: around 6 to 8 weeks. [M] A denial can be appealed only once, and the appeal also typically takes about 6 to 8 weeks. [M]

Application tips:
1. The form needs your name, email, phone number and the Google Ads Customer ID, plus business type, business name, owner name, full address, business phone number and website. [M]
2. The website should be working when you submit. [M]
3. New advertisers should create at least one campaign before requesting verification, otherwise it takes longer. [M]
4. Do not include your MCC ID. [M]
5. When the business operates under multiple names, provide the legal name. [M]
6. If you apply for another business, submit on the owner's behalf or have the owner submit. [M]
7. All locations sharing one Google Ads account must be reviewed before any can be approved. [M]
8. Where licenses are legally required, you must hold all of them. [M]
9. A mobile-only business enters the street address it uses for communications, typically the owner's home or office. [M]
10. The applicant must be available at the business location during the video call, and a vehicle-based business must have the vehicle nearby. [M]
11. To fix a wrong or outdated application, or to reschedule a missed video appointment, submit an Advanced Verification Request form. [M]
12. Respond quickly to verification team messages. [M] A business that did not pass can appeal using the form in the team's email. [M]

Rules attached to a verified status:
- Both you and each of your customers must be 18 or older. [M]
- You must comply with all applicable laws, give full and accurate answers, disclose government documents such as professional licenses honestly and up to date, and not say or imply you are a Google employee. [M] The Google logo and other brand elements may not be used without permission. [M]
- Verification fails if there is evidence of unauthorized, deceptive, misleading or consumer-harming business practices. [M]
- The identity shown to customers must be the true legal name or a registered fictitious business name, shown clearly where customers expect to see it. [M] Google may request documents such as a DBA (doing-business-as) registration certificate. [M]
- Aggregators (sites that list many providers) must display the business legal address in each page footer or on a contact or about page, and the typical price range in the top 20% of homepage and landing pages on desktop and mobile. [M]
- Google may require re-verification once every 12 months, and after significant changes such as moving locations or changing websites. [M] Changes that could affect the outcome must be reported promptly with an Advanced Verification Request form and your Customer ID. [M]
- Policy violations can cause temporary or permanent revocation of verification, with partial or complete inability to advertise on Google. [M] Status can usually carry over to Local Services ads with the same business name, website and address. [M]
- Information given is confidential and used only for verification. [M]

#### Other uses of the word "verification"
The Google Ads help pages also use "verification" for other things that are not advertiser verification:
- OAuth app verification (for apps that access Google data on a user's behalf). Unverified apps using sensitive or restricted scopes show an unverified app screen and are limited to 100 new users until verified. [M] Internal apps for one organization, test builds and Personal mode apps need no verification. [M] Changing scopes, redirect URLs, the client or the product name after verification may require verifying again. [M]
- Website domain ownership in Search Console, which must be completed before OAuth verification can be approved. [M]
- App Links verification, where developers set android:autoVerify to true. [M]

Sources: F256–F266, F267–F277, F278–F296, F297–F321, F323, F326–F330, F346, F359, F37, F38, F25, F26, F27, F147–F151, F279–F282, F389–F432, F114, F115, F453–F461, F94–F96, F215, F341, F435–F448, F312, F134, F135, F207, F273

### 2.4 Personalized advertising limits

Two kinds of limit shape what an advertiser can aim at and say. The first kind limits who may be targeted with data about their behaviour or traits. The second kind limits which topics, formats and places an ad may use at all. This section covers both, plus the account-level controls that go with them.

#### What personalized advertising means
[**Personalized advertising**](14-glossary.md#personalized-advertising) means showing an ad because of data about the person (pages they visited, a customer list the advertiser uploaded, interests Google inferred) instead of only because of the page or search they are on right now [I]. Google's policy pages say that extra policies apply to personalized advertising, and that this covers remarketing and custom audiences [M]. [**Remarketing**](14-glossary.md#remarketing) is showing ads to people who earlier visited your website or used your app [I].

The policy page for this topic sorts audiences into two families. **Predefined Google audiences** are built by Google. **Advertiser-curated audiences** are built from the advertiser's own choices or data. Which family is allowed depends on the topic of the ad, as the next part shows [M].

#### Sensitive categories
A [**sensitive category**](14-glossary.md#sensitive-category) is a topic where using personal data to target a person could reveal or exploit something private about them [I]. The policy page names two lists: "sensitive interest categories" and "access to opportunities" categories (housing, employment and consumer finance; section 2.5 covers those) [M]. The pages seen here do not print the full list of sensitive interest categories next to the rules. The data-collection page gives examples instead: adult activities such as gambling (except where the personalized ads policy permits), health or medical information such as buying medical services or drugs, information about committing or being accused of a crime, negative financial status such as a low credit rating or heavy debt, and divorce or marital separation [M]. Google also states that it does not use sensitive information such as health, race, religion or sexual orientation to tailor ads, and does not link cookie-type identifiers to those categories (statement dated 28 April 2023) [M].

| Situation | What the help pages say | 
|---|---|
| Ad promotes a sensitive interest category | Advertiser-curated audiences cannot be used. Predefined Google audiences still can [M] |
| Demand Gen and Discovery campaigns promoting a sensitive interest category | These campaign types use advertiser-curated audiences by default, so they may be restricted [M] |
| Ad is outside the listed categories | Both audience families can be used, subject to other restrictions [M] |
| Custom Segment audience that uses a sensitive creative or landing page | Serves only in Display campaigns, and only to non-sensitive audiences or contextually. Other campaign types cannot serve it [M] |
| Customer list | May not be combined with other criteria (for example a geographic limit) if that leaves a relatively small number of users. May not be used to target or promote sensitive interest categories [M] |
| Customer Match data | May not be used to identify sensitive interest categories of customers [M] |
| Conversion data | Conversion information related to sensitive categories may not be uploaded, and such conversions cannot be used for enhanced conversions or store sales uploads [M] |
| Where personalized ads are not permitted | Affinity segments place video ads using contextual signals only (signals from the page content, not the person) [M] |

#### Minors
Users under 18 are not eligible for personalized advertising of any kind, including predefined audiences [M]. A separate page says advertisers cannot target ads only to children under 13 (or the applicable age in their country) or serve them personalized ads [M]. In the EU, Google does not personalize ads for children until they reach the applicable age of consent in their country [M]. The pages give different age thresholds for different purposes (18, 13, and a country-specific age), and the material seen here does not say which wins when they overlap; see "What is not known" below.

#### Controls over data collection
A person who is signed in can view, add and remove the topics used for personalized ads in Ads Settings, and can opt out of personalized ads there, which includes the data segment built from website visitors and app users [M].

Advertisers also have switches. You may turn off collection of personalized advertising data for users who do not want personalized ads, or for your own compliance reasons [M]. The tag parameter `allow_ad_personalization_signals` defaults to true. Setting it to false stops use of remarketing data for personalized ads for that user, and it can disable data segment collection for users who opt out [M]. A California-wide switch also exists: you can exclude all users from California in the Audience Manager section, or turn off collection for chosen users by editing the Google tag [M]. Section 2.8 explains the stricter [**restricted data processing**](14-glossary.md#restricted-data-processing) setting. Turning on the linking option called Enable Personalized Advertising links audience lists and events or parameters to the linked Google Ads accounts [M].

Google's in-ad personalized advertising notice labels must not be modified or obscured [M].

#### Audience segment lifecycle and size
- A segment not used in targeting for 540 days is set to Closed automatically [M].
- Campaigns or ad groups that target or exclude a revoked, disabled, removed or closed segment stop serving. A disabled list that an ad group targets or excludes stops ads, so you must remove it [M].
- Remarketing lists that do not follow the personalized advertising policy may be disabled [M].
- Very granular segments can fail the minimum size and not be eligible to run [M]. An ad group whose stacked targeting reaches too few people will not show ads. The pages suggest removing some methods and adding them as Observation (a setting that only reports on an audience without narrowing reach), checking the reach estimates tool first, and widening the remarketing list or adding larger lists [M].

Why stacking shrinks reach: each added criterion keeps only the people who match all of them, so the pool can only get smaller [I]. Worked example, with assumed numbers: a customer list of 5,000 matched users restricted to a radius that contains 3% of them leaves about 150 people (5,000 × 0.03). If only 1% fall inside the radius, 50 remain. The Display minimum for data segments is 100 active users (see 2.6), so the first case can run and the second cannot [I].

#### Demographic and location targeting
Age options are 18–24, 25–34, 35–44, 45–54, 55–64, 65+ and Unknown. Gender options are Female, Male and Unknown. Demographic targeting can be combined with other strategies, and you can exclude categories [M]. When you target a demographic type, Unknown is selected by default. Some Display Network sites opt out of demographic targeting, so keep Unknown selected to reach them, and exclude it only if you want a narrow audience [M].

Location settings let you choose whether ads appear for a person's physical location, locations of interest, or both. The default advanced option uses physical location and/or location of interest. Targeting is best effort, with no guarantee of 100% accuracy, and targeting an area may also show ads in nearby, closely related areas [M]. Precise location information must not be sent to Google without first obtaining users' consent [M].

#### Content limits
The topic limits below are from the general policy pages. The reader should check the live policy for a specific product before relying on any row.

| Topic | Rule |
|---|---|
| Sexual content | Ads show only in limited scenarios based on the user's preferences, search queries, age and local law. Strongly restricted ads serve only on the user's sexual-content queries, age, local law and SafeSearch settings [M]. They can run in Google Ads but not on AdMob, Google Ad Manager or YouTube, and only on the Google Search Network (not Display or the Ad Manager Network) [M]. Format exclusions: app ads and app assets, Dynamic Display Ads, Gmail ads, image ads, reservation display ads and TrueView video ads [M]. Restricted content includes visible genitalia and female breasts, sex toys, strip clubs, sexually suggestive live chat and sexualized poses [M]. Underage-themed sexual content is disallowed even where a site follows government rules on that advertising [M]. Condoms promoted for preventing pregnancy or STIs without sexually suggestive marketing are an allowed example [M]. Example lists are guidance, not complete lists [M] |
| Sexual content enforcement | Google warns at least 7 days before suspending an account for these violations. After you save an edited ad or asset, automatic re-review typically takes 24–48 hours. Ads must also follow local law in every region targeted. Display & Video 360 users must follow the same policy [M] |
| Dating and healthcare | Dating and companionship ads may be restricted by category, user age, local law, SafeSearch and sexual-content queries. Some healthcare content cannot be advertised at all, other content only in certain locations [M] |
| Dangerous and abusive content | Cannot be promoted: recreational drugs, psychoactive substances, drug-use equipment, weapons, ammunition, explosives, fireworks and tobacco. Shocking content or hatred, intolerance, discrimination or violence is not allowed. Abusing the network includes malware and cloaking (hiding the true destination) [M] |
| Counterfeit, copyright, parked domains | The counterfeit policy covers the ad and the advertiser's website or app. Advertisers legally authorized to use copyrighted content must apply for certification. Ads may not link to parked domains that show only ad listings and links without unique, valuable content [M] |
| Legal responsibility | Advertisers must follow all applicable laws and Google policies, and can be liable for damages if they materially misrepresent that content is not infringing. Google reviews court orders aimed at third parties who posted allegedly unlawful content, and manually reviews an ad when notified of alleged defamatory content in it or its landing page [M] |
| Other | Exceeding account limits on ads or content does not meet technical requirements. Promoting content or behavior that risks harm to users, employees or the Ads ecosystem is not allowed. Only qualified advertisers can serve without impression limits where limited serving applies [M] |
| Spending limit | A daily spending limit can be applied when behavior, ad content or account activity is flagged and under investigation [M] |

#### Generative AI features in sensitive verticals
Accounts advertising in sensitive verticals such as sexual or political ads are not eligible for manually prompted (own-prompt) image generation, and Google limits which advertisers may use it [M]. Google AI is designed not to suggest generated images automatically for sensitive verticals such as political or pharmaceutical ads [M]. Generated ad content is held to the same content standards and enforcement as any other ad [M]. Generating prominent likeness, minors and children is currently not allowed [M]. Generated images carry identifying markup (including for Google Image Search) and a SynthID digital watermark that resists screenshots, filters and compression [M]. Certain political ads must disclose manipulated media uploaded from third-party tools [M]. Generative AI is described as experimental and may show inaccurate or offensive content [M].

#### Feature eligibility in sensitive verticals
| Feature | Rule |
|---|---|
| Message assets | Sensitive verticals and sub-verticals such as campaigns and elections are not eligible. New advertisers may see limited impressions until they gather positive user interactions [M] |
| Advanced Management tab features | Account must operate outside sensitive advertising verticals [M] |
| Creator content as an ad | You must secure rights first, which may need a separate agreement with the creator. Sponsored creator content should be labelled as a paid product placement [M] |

#### Sports lineups on YouTube
Packages of live sports content on YouTube carry their own category bans.

| Package | Not allowed or not recommended |
|---|---|
| Sports Lineup (YouTube TV) | Alcohol and gambling are not recommended and may prevent video ads from serving [M] |
| Women's Live Sports Lineup | Gambling, religion and sexual health [M] |
| College Sports Lineup | Gambling, religion, sexual health, alcohol, and broadcast or cable programming; reserved-media booking supports only a limited set of targeting options [M] |
| NBA Lineup | Religion, sexual health, broadcast/cable/streaming providers, pharma and prediction markets [M] |

The Live Sports Lineup package allows targeting by affinity, life event, in-market, custom intent and detailed demographic segments, and you can choose or exclude sports content [M]. Reservation campaigns exclude remarketing, keywords, radius targeting and Customer Match segments, while other targeting including negative keywords is available. After changing account-level settings such as content suitability or negative lists, re-quote a live reservation campaign to avoid delivery issues [M]. YouTube Select and first position targeting exist only through reservation premier reach; first position covers 15- and 30-second non-skippable, skippable, bumper and Shorts ads, and in-stream first position ads must target a YouTube Select lineup [M].

#### Account sign-in for sensitive actions
Users who sign in with free-domain email addresses (for example a consumer webmail address) will be blocked from sensitive actions such as account-linking updates and user access changes, and must move to a corporate email domain. This is currently a pilot for a subset of advertisers, who receive an email if enrolled; the list of sensitive actions is incomplete and can change without notice [M]. Everyone who performs those actions must sign in with a corporate address that has the right access, and an attempt with a free-domain address shows an in-app prompt to switch [M]. Steps to add a corporate user:
1. Ask an account Admin to sign in.
2. Click the blue plus button to invite a user.
3. Enter the corporate email and assign an access level such as Admin or Standard.
4. If the account has 3 or more active administrators, the invite or privilege change triggers Multi-Party Approval, which another admin must approve [M].

#### If an ad is flagged under this policy
A flagged personalized-advertising ad has three fixes: edit targeting, edit content, or appeal [M]. If you will not change the landing page content, you can edit the ad to point to a different compliant page [M]. Section 2.2 covers appeals in general.

Sources: F469–F483, F486–F493, F498–F503, F506, F507, F510–F513, F515–F522, F524–F529, F531–F548, F552–F557, F560–F567, F572–F574, F577–F583, F585–F594, F616, F618–F620, F628–F631, F677, F748, F761, F764, F797–F804, F819, F833, F834, F853

### 2.5 Housing, employment and credit

Some ads change a person's access to a home, a job or money. For these, Google removes several of the usual targeting tools, so that an ad for an apartment, a job or a loan is not shown or withheld based on who the person is. The help pages call these the "access to opportunities" categories, and name them as Housing, Employment and Consumer Finance [M]. (The pages seen here do not define the three categories in detail; see "What is not known".)

#### What is blocked and what is allowed
| Targeting tool | In Housing, Employment or Consumer Finance ads (US and Canada) |
|---|---|
| Age, gender, marital status, parental status demographics | Cannot be used [M] |
| ZIP code location targeting | Cannot be used [M] |
| Radius, city and country-based location targeting | Allowed [M] |
| Radius size | At least 1 km around the location [M] |
| Canada postal codes | The first 3 characters (the forward sortation area, FSA) may be used [M] |
| Predefined Google audiences | Allowed, except for the listed demographics above [M] |
| Advertiser-curated audiences | Must be removed from ad, asset group and campaign targeting to clear a sensitive-category flag [M] |

Why a radius floor and no ZIP codes: the pages do not say. A plausible reading is that very small areas can stand in for protected traits, but that is not stated, so treat it as unconfirmed [I].

Worked example: a US lender runs a consumer finance campaign aimed at adults 25–34 in ZIP code 94110. Both the age range and the ZIP code are blocked. A compliant version targets the city of San Francisco, or a 5 km radius (above the 1 km minimum), with no age or gender restriction [I].

#### Where the controls are in the product
The Tools icon is in the top right corner of the Google Ads screen. Audience manager (including device ID list uploads) opens from Tools, and Location manager opens from Tools under Shared library [M]. Verification status and ad restrictions are tracked in the Policy manager section of the account [M].

#### Reading the status and fixing a flag
An ad with the status Eligible (limited all locations) cannot run in your targeted locations because of policy restrictions together with your targeting settings [M]. The fix for a flag from this policy is to change the targeting (remove the blocked demographics, ZIP codes or advertiser-curated audiences) as in the table above, [M]. A common mistake to watch for is removing an advertiser-curated audience at campaign level but leaving it on an asset group or ad, since the fix names ad, asset group and campaign targeting together [I].

Call ads and call assets have a related access limit: raising bids does not help a call ad affected by access restrictions, and the restriction may depend on payment history with Google [M].

Sources: F486, F494–F497, F600–F602, F604, F623, F624, F627, F632, F633, F635

### 2.6 Customer data policies

This section covers what customer and visitor data may be uploaded or collected, how it must be formatted, how long it lives, and what happens if the rules are broken. The core rule set is called the [**Customer Match policy**](14-glossary.md#customer-match-policy). Customer Match is the feature that lets an advertiser upload a list of its own customers (emails, phone numbers, addresses or device IDs) so Google can match them to Google accounts and show ads to them or exclude them [I].

#### Who may use Customer Match
The account or manager account needs a good history of policy compliance and a good payment history. Accounts that fail those criteria are currently ineligible [M]. Beyond that there are tiers:
- All policy-compliant advertisers can use Customer Match in the Observation setting (reports on the list without narrowing who sees ads) and for Exclusions (keeping the list out of a campaign) [M].
- Accounts with 90 days of Google Ads history and more than USD 50,000 total lifetime spend can use the Targeting and Observation settings, manual bid adjustments and Exclusions [M].
- Google may remove access from any advertiser, including those with partial access, if their ads could harm users or create a poor experience [M].

The help page lists Exclusions both among features open to all policy-compliant advertisers and among those that need 90 days and USD 50,000. The page's wording is not fully consistent, so test in your own account (see "What is not known"). Worked example: an account 120 days old with USD 42,000 lifetime spend has the history but not the spend, so on the stricter reading it is limited to Observation (and, by the looser reading, Exclusions) [I].

#### What data may be uploaded
- Only information collected in a first-party context (directly from your own customers) may be uploaded [M].
- If you do not sell through retailers, upload only first-party data. If you do not sell directly to customers, you may upload data that a retailer collected when customers shared it directly with that retailer [M].
- When relying on a retailer's data, get written confirmation that the retailer complies with these policies, plus written agreements where the law requires them. The same written confirmation applies to an authorized Third-Party Uploader [M].
- Your privacy policy must disclose that you share customer data with third parties who perform services for you, and you must obtain consent for sharing where the law or Google policies require it [M].
- Upload only through Google's approved API, tagging implementation or interface. If Google builds Customer Match lists automatically from your uploads, the policies apply to those too [M].
- Do not send personally identifiable information (PII) to Google through data segment tags or product feeds. Ads that collect PII are not allowed, except Gmail ads with HTML forms that meet Demand Gen format requirements [M].
- Sensitive-category data may not be used or uploaded (section 2.4). You must also follow applicable data protection and privacy laws and industry codes [M].
- Before uploading you tick a checkbox confirming the data was collected and shared in compliance with the policies [M].

#### Upload file format
| Item | Requirement |
|---|---|
| File type and encoding | CSV in ASCII or UTF-8. UTF-16 is not supported [M] |
| Column headers | Exact English names. Data rows may be in any language [M] |
| Hashing | Upload plain text (Google Ads hashes it with SHA256) or hash it yourself with hex SHA256. The + in phone numbers is optional for plain text and required for hashed data [M] |
| Several entries per customer | A file may include multiple Email, Phone or Zip columns [M] |
| Mobile Device ID | Must be the only column header, cannot be mixed with other types, each upload links to one app that matches the ID type [M] |
| IP address and timestamp | Optional. Headers are "User IP address" and "User interaction timestamp"; a timestamp cannot be sent alone without an IP address or PII. Sent unhashed, and Google uses them unhashed to improve matching [M] |
| Better match | Include several match keys (for example Email and Phone) and US postal codes with 4-digit extensions [M] |

Hashing means turning a value into a fixed string with a one-way function, so the original cannot be read back from it [I]. Google says it never sees raw identifying data when you hash, and it deletes the uploaded file after the match run [M].

Worked example of a match rate [I]: you upload 1,000 rows and 650 match Google accounts, so the match rate is 650 ÷ 1,000 = 65%. Match rates are shown only for API uploads with at least 100 matched unique users, so a 90-match list would show none [M]. Processing can take up to 48 hours, and progress is checked under Audience Lists [M].

#### Maintaining a list
| Action | What it does |
|---|---|
| Add members | Appends new records [M] |
| Replace members | Overwrites the list with a new file [M] |
| Remove List | Deletes the list entirely [M] |

Google advises appending regularly rather than replacing whole lists, and accounting for users inactive 30 or more days or who opted out of personalization [M]. Refresh lists regularly, for example by continuous CRM syncing or manual uploads [M]. Membership lasts at most 540 days, and a list needs at least 100 members added or updated within the last 540 days to stay eligible [M]. Worked example: a member added on 1 January 2026 drops out after 540 days, which is 25 June 2027 (365 days to 1 January 2027, then 175 more) [I]. If conversion-based customer lists are ticked in Account Settings, generated lists appear under Audience Manager > Audience Segments [M].

For new integrations, Google recommends Data Manager (including manual connections, such as from Shopify) or the Data Manager API, and advises against the Google Ads API for new Customer Match integrations. A practitioner reports that new API integrations can only connect through the Data Manager API [M].

#### How Google handles uploaded files
Uploaded Customer Match files are used only to create audiences and check policy compliance, are shared with other Google teams only for those purposes, and are not shared with any third party including other advertisers. Files uploaded through the Google Ads API are promptly deleted once those processes finish [M]. Another advertiser cannot use your data segments or similar lists without your consent [M].

#### Website and app data segments (remarketing lists)
A [**data segment**](14-glossary.md#data-segment) is a list of people built from your website or app visits and custom parameters [I]. They are created from Tools, then Shared library, then Audience manager [M].
- Visitors are added within seconds of loading a page with the Google tag, or the Google tag plus an event snippet. You can pre-fill with the previous 30 days of visitors or start empty [M].
- The dynamic remarketing event snippet can send custom parameters, such as product price and page type [M].
- To remarket to app users you must first enable app data collection; change it from the App analytics card via Details and the 3-dot menu, Edit source [M].
- Combining conditions: a visitor joins only if they match all AND actions and at least one OR action. With the equals condition the page URL must match exactly what you entered [M].
- Duration: default 30 days and maximum 540 days on both Display and Search. A longer value is capped, and visitors leave at the maximum [M]. Google-provided segments remove users inactive for more than 18 months [M].
- Minimum size: Display needs at least 100 active visitors or users in the last 30 days. Customer lists uploaded or refreshed after 1 February 2024 need 100 active users, while lists uploaded before that date still need 1,000 matched users [M].
- When a visitor is in several segments, ads from the campaigns for all those segments are eligible, and the highest ad rank wins [M]. Only signed-in Gmail users can be added to Gmail segments [M].
- You can see data source hits hourly for 7 days or daily for 30 days [M]. Audience segment data refreshes weekly, with 11 months of monthly views, and Search data looks back 3 years [M].
- Hotel campaigns support only the Your data segment type, and Target frequency video campaigns support neither Custom segments nor Your data segments [M].

#### Data retention and deletion
From 1 June 2026, Google Ads keeps hourly, daily and weekly data for 37 months and monthly, quarterly and annual data for 11 years [M]. Worked example: hourly data from 1 July 2026 stays available until about 1 August 2029 (37 months later) [I]. Store sales uploads: unmatched transaction data is deleted after 30 days and matched data after 6 months [M]. Google cannot identify specific Floodlight or Conversion Tracking user data for a deletion request, because of privacy-by-design and data minimization [M]. The Google Analytics User Deletion API deletes data for individual identifiers from Analytics properties [M]. In some cases data cannot be found, and Google may keep limited data to prevent abuse and enable billing [M].

#### Enforcement
For serious or repeated Customer Match violations the account may be suspended immediately, without notice. If requested corrections are not made, the advertiser may lose Customer Match or have Google Ads access suspended [M]. After an audit, if a partner does not engage or show good faith, Google may suspend advertiser audience functions and/or conversion measurement [M]. Google Ads Support handles errors, data and policy issues but not API-usage questions [M].

Sources: F571, F637–F652, F658–F666, F668, F669, F679–F688, F690–F693, F695, F696, F700–F703, F705–F731, F737–F742, F745, F746, F754, F755, F762, F775, F805, F806, F812, F813, F824, F827, F845, F859

### 2.7 EU user consent policy

The [**EU user consent policy**](14-glossary.md#eu-user-consent-policy) is Google's rule that advertisers (and publishers) who use Google's ad products must get legally valid consent from end users before cookies, local storage or personal data are used for advertising, where the law requires it, and must pass the user's choice on to Google [I].

#### Scope and core duties
The policy requires disclosures to users in the European Economic Area (EEA) and the UK. Advertisers must get consent for cookies or local storage where legally required, and for personal data used to personalize ads [M]. The consent banner must be shown to users from all EEA countries, the UK and Switzerland [M]. Google Ads says it follows the policy and related privacy measures itself [M]. Use of the Privacy Sandbox APIs is also subject to the policy [M]. Users and advertisers in the EU may have extra redress options under the Digital Services Act [M].

#### What the consent notice must contain
1. A clear notice that lets users take affirmative action, such as clicking an OK or I agree button [M].
2. A statement that personal data or cookies may be used for ad personalization, with the words "ads personalization" on the first layer (the first screen the user sees) [M].
3. Disclosure of which third parties, including Google, can access the data you collect, and a clear statement that data will be shared with Google, in the banner or privacy policy [M].
4. Granular, specific choices for each IAB purpose [M].
5. Any existing Google policy link must point to the business.safety.google/privacy page. The Google Business Data Responsibility link can sit on the notice or on a privacy policy page whose link is visible on the first layer [M].
6. No cookies set before consent where consent is required [M].

Using a Google-certified consent management platform (CMP, the software that shows the banner and records the choice) is allowed but not required for advertisers, yet publishers must use a certified CMP that follows TCF requirements. Using a listed CMP does not guarantee compliance, because that depends on the message actually shown [M].

#### Passing consent to Google
Advertisers must send validated end-user consent signals for EEA traffic that reflect the user's preferences, using either [**consent mode**](14-glossary.md#consent-mode) or the IAB Transparency and Consent Framework (TCF, an industry standard for recording consent by "purpose"), and must implement the latest version correctly [M]. Google recommends using TCF v2.0 or consent mode, not both, to avoid unintended interactions. When TCF and tag signals conflict, Google applies the most privacy-protective combination [M].

With Advanced consent mode or consent mode APIs, set `ad_storage` to denied by default for the EEA and UK. Google tags can avoid reading or writing cookies until consent using the consent default command. Google Publisher Tags will not use cookies or local storage for non-essential purposes without consent when tag and CMP are implemented correctly [M]. One CMP vendor's help page notes that switching on its Google Consent Mode option inserts the boilerplate code and sets default consent settings [M]. For App ads you must build a consent banner that protects privacy and meets regulatory standards [M].

#### TCF purposes in practice
| Rule | Detail |
|---|---|
| Purposes 1, 3 and 4 | Google is not flexibly registered for them and always requires consent [M] |
| Purposes 2, 5, 6, 7, 9 and 10 | Google is flexibly registered and defaults to legitimate interest unless the CMP restricts it to consent [M] |
| Purposes 3 and 4 missing | Events are not used for ads personalization or remarketing lists [M] |
| No consent to purposes 1, 3 or 4 | No TC string should be generated or those purposes must show as deconsented; no Additional Consent string, or it must show no consented vendors [M] |
| No consent for Purpose 1 | Publishers should not call the AdSense for Search ad tag [M] |
| Timing | Without manual conversion-tag calls, the CMP must implement getTCData and return tcloaded, or cmpuishown plus useractioncomplete, within 500 milliseconds [M] |

Worked example [I]: a user in Germany clicks "reject" on the banner. The CMP records no consent for purposes 3 and 4, so Google does not use that visitor's events for ad personalization or remarketing lists. If the same banner records consent for all purposes, the events can feed audiences.

#### Audit and enforcement
If a partner does not engage or show good-faith effort after an audit, Google may suspend advertiser audience functions and/or conversion measurement [M]. Google Ads accounts may be suspended for violating policies or the Terms & Conditions [M]. Another consent-related duty: precise location must not be sent without consent [M].

Sources: F466, F467, F751–F753, F756–F761, F768–F770, F775–F794, F808, F825, F826, F842, F843, F857

### 2.8 US state privacy and Privacy Sandbox

#### General legal duties
Advertisers must follow applicable laws, regulations and Google policies, including data protection and privacy laws and industry codes. Financial-product ads must follow state and local rules in each location targeted, and political ads must follow local campaign and election laws in each area targeted [M]. Data uploaded to Processor Services falls under the Google Ads Data Processing Terms [M].

Political ad disclosures: an ad paid for by a candidate or campaign must say the candidate approved it. An ad not paid for directly by a candidate must say that the candidate (or any candidate) did not approve it, and must say it was paid for by the advertiser's name [M].

#### Privacy policy content for data segments
If you use data segments on your site or app, your privacy policy must describe how you use data to advertise online, say that third-party vendors including Google use cookies or device identifiers to serve ads based on past visits or app use, and explain how visitors can opt out through Google's Ads Settings. If you use Google Marketing Platform pixels, you may instead point to the Google Marketing Platform opt-out page [M].

#### Restricted data processing (RDP)
[**Restricted data processing**](14-glossary.md#restricted-data-processing) is a setting for US state privacy laws that makes Google restrict how it uses certain unique identifiers, limiting them to certain business purposes, from the point it is enabled onward [M]. The pages describe it as tied to US state privacy laws (the U.S. State Privacy Laws Addenda) [M].

| Fact | Detail |
|---|---|
| Effect on audiences | Adding users to remarketing lists and related functionality is unavailable going forward [M] |
| California and Customer Match | Not available in California for advertisers using cross-context behavioral advertising (ads based on data from other businesses' sites), including Customer Match (as of 1 July 2023) [M] |
| Deletion commitments | Apply backward to data processed while RDP was on. For data transferred before RDP was enabled, Google offers no user-specific deletion tools [M] |

How to enable it (only one option is needed) [M]:
- The `restricted_data_processing` tag parameter. It defaults to false; true makes Google limit use of certain data. It can be set per user in the Google tag, or dynamically from a data layer variable on Google Ads tags in Google Tag Manager [M]. With the old Google Ads tag, use `var restricted_data_processing = "true"` [M].
- A checkbox in Data manager (Tools menu), covering all users in US states with ad-targeting regulations. It is not needed if you edit the Google tag. It stops California users being added to data segments [M].
- Google Ads API server-to-server remarketing pings must include rdp=1 to count as restricted [M].

Worked example [I]: an e-commerce site sets the parameter to true only when its consent tool sees a visitor from a regulated state. That visitor is not added to remarketing lists, while other visitors are.

#### Privacy Sandbox and Protected Audience
Privacy Sandbox is Google's set of browser technologies meant to serve ads without third-party cookies [I]. With the Protected Audience API, the browser stores advertiser-defined interest groups and runs the ad auction on the device. A browser can stay in an interest group for up to 30 days under the guidelines [M]. Existing regulatory restrictions and consent controls must be honored, and use is subject to the EU user consent policy. Users can view and manage their interest group list or turn off the APIs entirely [M].

#### Other consent-related tools
Your own site must also respect users who opt out in Google's tools: signed-in users control data use through Web and App Activity settings in Google My Activity [M]. Search Lift results are released only when privacy thresholds on minimum impressions and search volume are met [M].

Sources: F484, F485, F667, F743, F760, F828–F832, F834–F839, F846–F853, F859, F860, F862–F871

### 2.9 Regional rules and Vietnam

Google Ads is one product used in many countries, but a number of its rules, features and data options change depending on where the advertiser is, where the ad is shown, or where the user is. This section collects the regional rules that the platform's help pages document, and then states plainly what they do not document for Vietnam. As of December 2026, the pages describe far more rules for the EU, the UK, the US and a few named countries than for Vietnam.

#### Where Google Ads is available at all
Google publishes its availability as lists of countries grouped into regions. If your country is missing from one region's list, you are told to check the other regions too, because the lists are split by region and not by one global table. If a country appears in no region, Google Ads is not available there [M].
Sources: F908, F909

#### Local law sits on top of Google's own policies
Every advertiser must follow local legal requirements, including rules about advertising to users under 18, and also all Google Ads policies [M]. The two layers are separate: an ad can pass Google's review and still be restricted because of local law. The help pages say that even an ad with no serving status can have serving restrictions under local legal requirements [M]. The practical consequence is that "Eligible" in the Status column of the Ads tab (where you find an ad's approval status) is not a statement that the ad can run everywhere [M].

Three examples of local law written into the policies:
- A **prediction market** advertiser (a business that offers contracts whose payout depends on a real-world outcome) must be a licensed provider holding all applicable local financial, commodity and/or gaming licenses. Prediction market ads are allowed only in the locations listed in the policy's location section, only if all listed criteria are met, and only when the account has Google certification and approval [M].
- Most cryptocurrency advertisers must be certified by Google, though some limited circumstances do not require it. Exchanges, wallets and coin trusts need certification [M]. Where certification is required, such as for financial services, healthcare and medicines, it must be applied for through Google [M].
- Local Services advertising (ads for local service businesses): licensing requirements differ by city, county and state, so the advertiser should check with local authorities. Professional license details are entered only if you have a license; otherwise those fields are left blank [M].

Some ad formats are also unavailable to an advertiser until it meets format requirements or completes certification, and advertisers in beta programs for new formats should ask their Google Ads representative or support for the format-specific policy requirements [M].
Sources: F934, F920, F936, F937, F935, F1251, F1252, F1249, F1250, F1090, F952, F1325, F1194

#### AI disclosure labels by region
An **AI label** is a visible statement that an ad's creative was made or edited with artificial intelligence. Google's pages say that in the EU, India, New York, California, South Korea and Vietnam, ads with certain AI-generated or edited assets must carry disclosures or labels saying they were made with AI [M]. Another page makes the same point more generally: several jurisdictions require such labels [M].

Where the label is added: either directly in the creative, or through the AI label setting in Google Ads, Display & Video 360, Campaign Manager 360, Merchant Center and Ads Editor [M]. The limit on this setting matters for decisions: using the AI label setting does not by itself guarantee compliance with any specific AI regulation [M]. So the setting is a tool, and the advertiser still has to check each jurisdiction's own rule.

Common mistake: assuming that because the platform offers a label setting, the legal duty has been met. The platform says otherwise.
Sources: F905, F883, F884, F1013, F1257

#### Data matching rules that depend on region
When you upload customer data to build a list for matching (the Customer Match mechanism covered earlier in this module), the **country** field and a few identifiers behave differently by location.

- Combined matching can use any mix of 8 supported headers: Email, Phone, First Name, Last Name, Country, Zip, User IP address and User interaction timestamp. Mailing address matching must include all four of First Name, Last Name, Country and Zip [M].
- Country uses ISO 2-letter codes (3-letter codes are also accepted for plain text), and the country code must be included even when all customers are in the same country [M]. Phone numbers must use the **E.164** standard, which is the international format with a plus sign and country code, for example +12345678910 [M]. A US number written (234) 567-8910 therefore becomes +12345678910 [I].
- Google Ads does not support IP address and timestamp matching in the EEA (European Economic Area), the UK or Switzerland, so IP sharing must be excluded there [M]. In practice an advertiser whose file contains IP addresses must remove that column for those customers rather than expect partial matching [I].
- Mobile Device IDs, IP addresses and timestamps must be sent unhashed, and hashing device ID lists is not supported [M].
- Even a correctly uploaded customer can fail to be personalized: privacy rules, turned-off ads personalization and under-18 policies can stop Google personalizing ads for certain users even if they are in a targeted list [M].
- Spend thresholds written in USD are checked on a converted basis: spend in other currencies is converted to USD using the average monthly conversion rate for that currency [M].
Sources: F874, F875, F876, F877, F878, F1007, F1291, F882, F1290

#### Children and teens
Advertisers cannot target ads to show only to children under 13, and cannot target ads to show only to teens under 18. Parents can create a Google Account for a child under 13 with Family Link, and ads may show to those accounts [M]. An advertiser can ask, through a form, for ads to be excluded from signed-in users under 13; this covers Search, Display and Shopping ads, and works when Google recognizes an under-13 user [M]. The reach consequence: this exclusion depends on Google recognizing the user, so it is not a guarantee about every impression [I].
Sources: F1229, F1230, F1231, F957, F958

#### Targeting that is restricted or limited by country
- **Household income** targeting (a Detailed Demographics option that sorts households into income buckets) is available for Demand Gen campaigns in 21 listed countries, including Russia, and for Display, Performance Max, Search and Video campaigns in 20 listed countries, without Russia [M]. The buckets are Top 10%, 11-20%, 21-30%, 31-40%, 41-50%, Lower 50% and Unknown [M]. Stacking several specific demographic groups can limit how many people your ads reach, and excluding Unknown might stop a substantial number of people from seeing your ads [M]. You can also raise or lower bids for a group while ads still show to everyone [M].
- In the US and Canada, Access to opportunities audiences cannot be targeted by gender, age, parental status, marital status or ZIP codes [M]. This is the regional form of the housing, employment and credit rules covered earlier in this module.
- Data segments must not be used to target an overly narrow or specific audience, and negative remarketing lists must not be used for positive personalization [M].

Worked example: an advertiser in a country absent from the household income list selects "Top 10%" for a Display campaign. The help pages give no fallback behavior, so the advertiser should expect the option to be missing and plan targeting around other signals [I].
Sources: F931, F932, F1227, F933, F1232, F1233, F1054, F897, F1055

#### Account, product and campaign availability that varies by place
| Item | Regional rule as stated | 
|---|---|
| Account type | A new account can be set up as Individual or Organization, but in some countries, such as UAE and Saudi Arabia, only Organization account types are supported [M]. |
| Changing account type | Allowed only once; if the pencil icon beside Account type is missing, contact support; billing history stays on the Billing transfers page; a monthly account limit does not carry over; the transfer usually completes immediately but may take up to 24 hours [M]. |
| Pay-per-lead campaigns | Cannot target locations outside the country where the business is located; ads appear only in local searches for the selected business category and services [M]. |
| Creator list management | Available to active Google Ads accounts in a YouTube Partner Program location, unless on the feature blocklist [M]. |
| Insights data | Must be available in your country before you can review it [M]. |
| Smart campaigns | The default campaign type for new Google Ads users in every country where Google Ads is available; the interface is in 44 languages, and these differ from the languages you can write ads in [M]. |
| Message assets | Beta, so may not be available to every account; Facebook Messenger and Zalo assets require a URL with a username; for Zalo a custom URL name or account ID can be used instead of the default URL [M]. |

Sources: F1047, F1048, F1049, F1050, F1051, F1052, F1053, F916, F917, F910, F919, F959, F1339, F1340, F1082, F1085, F1086

#### Transparency requirements: the Ads Transparency Center
The **Ads Transparency Center** is Google's public search tool for ads. You can search advertisers by advertiser or website name and filter by date and targeted location [M]. For ads served in the EEA, Google provides API access to the data, and use of that data is subject to the Center's terms of service [M]. Google may give regulators and self-regulatory organizations API access to existing data about ads served outside the EEA [M]. For ads served in certain countries or regions, the Center also shows targeting information, total recipients per ad and an ad subject label [M]. Advertisers are responsible for the accuracy of the payer name shown on their ads, and on YouTube the My Ad Center disclosure opens from the info icon or the 3-dot icon [M].
Sources: F963, F964, F965, F966, F967, F1378, F1379

#### Government and legal requests
Government requests that cause an ad disapproval are forwarded to the advertiser where permitted by law, and are counted in the Transparency Report [M]. For copyright, only the copyright owner or an authorized representative can file a DMCA (US Digital Millennium Copyright Act) infringement notice [M]. If a claimant starts legal proceedings after a valid counter-notification, Google will not re-approve the ads until a court order rules in your favor [M]. Trademark complaints are accepted only against specific advertisers identified by their URLs, in countries and industries where the owner has shown trademark rights [M]. A parent or subsidiary relationship to the trademark owner is accepted only if public resources such as Dun & Bradstreet confirm it [M].
Sources: F895, F1035, F894, F939, F1046

#### Vietnam: what the platform documents
The help pages found name Vietnam in two places:
1. Vietnam is on the list of regions that require AI disclosures or labels (see above) [M].
2. Message assets support Zalo, a messaging service, which needs a URL with a username (see the table above) [M].
For advertiser verification, the help pages say that the link in the verification request lists the accepted documents and instructions [M]. That link is the platform's own place for the list; the document types by country below come only from an AI assistant answer and are treated as claims to check.
Sources: F905, F1085, F1086, F896

### 2.10 Policies affecting Performance Max

**Performance Max** is a cross-surface campaign type: one campaign, built from assets (text, images, video) and audience signals, that Google runs across several of its channels. Demand Gen and App Campaigns are other cross-surface types [M]. Because you do not choose placements one by one, the policies that matter most are the ones about consent and measurement, the data you feed in, the assets you upload, and the landing pages you send people to. The sub-sections below take these in order.

#### Consent and measurement
**TCF** is the IAB Europe Transparency and Consent Framework, the industry standard through which a website's consent banner tells Google what the user agreed to. It is numbered by "purposes". TCF Purpose 7 (measure ad performance) is required by Google Ads for all conversions; without it Google Ads records no conversion [M]. Why this matters for Performance Max: the campaign optimizes toward recorded conversions, so a missing consent signal removes the data it learns from [I].

How to enable it, step by step:
1. Add the `gtag_enable_tcf_support` line above the Google tag or Google Tag Manager (GTM) snippet on every page that has Google Ads tags; it can go anywhere above that snippet [M].
2. For manually invoked conversion tags, the getTCData response with `tcloaded`, or `cmpuishown` plus `useractioncomplete`, must be sent within 500 milliseconds [M].
3. Using a consent management platform (CMP, the banner software) from Google's CMP Partner Program, or any third-party CMP, is not required [M].
4. If you use the TRUENDO CMP, its script must be pasted at the very top of the site head section, which is critical for it to work; test the GTM container with Preview before publishing, and select Publish in the TRUENDO console to save the banner setup [M].

Related behaviors:
- **Conversion modeling** uses Google AI to estimate the impact of marketing when some conversions cannot be tied to ad interactions [M].
- The `allow_ad_personalization_signals` parameter does not turn off conversion tracking, and setting it applies to every product configured through the same Google tag [M].
- Turning off the Google tag's first-party cookies is not recommended because it makes conversion measurement less accurate [M].
- Google tag gateway processes only Google first-party cookies; non-Google first-party cookies forwarded through it are dropped and not processed or stored by Google [M].
- Audiences populate only if cookies such as SNID, NID, ID or IDE are correctly implemented on the website, and Google Signals must be enabled in Google Analytics [M].
Sources: F972, F1004, F1005, F1006, F1033, F1121, F1122, F1123, F976, F1375, F1376, F1218, F1162, F1163, F1207, F1208

#### Audiences and lists in Performance Max
Performance Max **audience signals** are suggestions about who is likely to convert. They do not restrict ads to the users in those audiences [M]. Google recommends applying as many audience list types as possible at the same time for cross-surface campaigns [M]. For custom segments, the system picks a segment focused on reach, consideration or performance based on campaign goals and bidding [M]. Dynamic prospecting uses Google AI to predict which feed products buyers want from past feed performance and user behavior [M].

Rules for the lists themselves:
- A remarketing list needs at least 100 active visitors in the last 30 days before ads will show; a list below Google Ads' minimum active user thresholds will not serve [M]. Only segments with more than 100 active users can run ads [M]. A new list can take 48 to 72 hours to fully populate [M]. Worked example: a new list with 60 active users after 3 days serves nothing; once it passes 100 active users, ads can serve [I].
- The **membership duration** is how long a user stays on a list after the last qualifying visit. Each visit to a page with an event snippet resets the visitor's clock to the full duration [M]. Example: with a 30-day duration, a visitor seen on day 1 and again on day 20 stays on the list until day 50, not day 30 [I].
- A customer list's membership duration is at most 540 days. The Remove members option deletes the specific customers identified in the file. If a list shrinks unexpectedly, check whether membership durations expired or users were removed [M].
- Rule logic for website visitors: actions within one rule are joined by OR, so matching one is enough; with AND a visitor must meet all action rules. More OR rules make more visitors qualify, possibly producing a very large list with people outside the intended audience; AND can make a segment smaller. The order of rules does not change who is added [M]. Content after a hashtag in a URL is not used when evaluating rules [M].
- Mobile Device ID lists show In progress until upload finishes, up to 24 hours, and in the Google Ads API the UserList must have `upload_key_type` set to MOBILE_ADVERTISING_ID [M].
- Two help pages seem to differ on changing duration: one says changing a segment's duration after it has members applies the new duration to everyone already on it and to future members, another says to change a remarketing list's duration you should delete the original list and create a new one, and that shortening then restoring a duration does not delete users [M]. See "What is not known".
Sources: F995, F930, F973, F996, F997, F956, F926, F1198, F925, F1206, F879, F880, F881, F948, F947, F949, F950, F1282, F944, F960, F1002, F1205, F890, F891

#### Assets: what you upload and what Google changes
| Topic | Rule as stated |
|---|---|
| Business name and logos | One business name and up to 5 logos per Performance Max campaign at campaign level. A business name is required, so it can be edited but not removed. Dynamic business logos are available globally for Search and Performance Max. Reporting on business name and logo performance is currently only for Search and Performance Max [M]. |
| Image enhancements | New Performance Max campaigns are opted in by default. Logos with excessive white margins may be cropped to zoom in on the logo. To change it, open the campaign's Settings (gear icon in its row on the Campaigns page), check or uncheck Image Enhancement or Landing page images under Asset optimization, then Save [M]. |
| Image rules | High pixel density; blank space not more than 80% of an image asset; upload images without superimposed text or logos so they can be placed on all channels [M]. |
| Asset counts | Maximum per type: 4 text, 20 images, 20 videos, 20 HTML5 where applicable. When the maximum is reached, replace assets ranked Low (Low, Good or Best appear after Learning status ends) [M]. |
| Text style | Two headlines both ending in exclamation points cannot be combined; sensationalism, excessive exclamation points, improper spacing and emojis are listed as styles to avoid [M]. Google Ads mixes and matches standalone text phrases to make versions, and does not translate ads [M]. |
| Video | Include captions because some inventory defaults to audio off [M]. |
| HTML5 | Custom HTML5 creatives for Performance Max support only dynamic HTML5 for the retail vertical [M]. Animations in image ads may loop only within 30 seconds [M]. |
| Pausing creative | Pause only when necessary, since long gaps without creative can hurt performance and cause under-delivery [M]. |
| Message assets | Work with Search and Performance Max; pair with Max conversions or tCPA (conversion-based) or Target ROAS and Max conversion value (value-based) [M]. |

Sources: F977, F978, F979, F980, F985, F986, F1107, F1108, F1262, F1263, F1264, F1258, F1273, F1274, F1259, F1260, F1261, F998, F1275, F1268, F1000, F1184, F1003, F982, F983

#### AI-generated assets
Google AI can generate image assets showing adult people and faces, which can be saved to the Asset Library; people and face generation is limited to adults [M]. Writing your own image prompts is restricted to eligible advertisers: the account must be active and have run ads for at least 30 days, and the rollout is gradual, so an eligible advertiser may not see it yet [M]. Prompt refinement analyzes your prompt and suggests more detailed wording; Revert removes the rewritten text and restores the original [M]. After a starter image is selected and its background removed, a suggested prompt is generated from the image [M]. Where AI labels are required, see 2.9.
Sources: F1265, F1266, F1139, F1140, F1169, F1170, F1141, F1142, F1143

#### Location, spend and bidding
- Google Ads determines physical location from the device where possible, or by other methods; cell tower data is used when Wi-Fi or GPS is unavailable [M]. Check overall performance metrics to confirm location settings meet your goals [M].
- Pay-per-lead Performance Max campaigns cannot target outside the business's country, and their default bidding is MaximizeConversions [M].
- From May 2026, geo-targeting is recommended on dynamic brand segments to avoid paying for irrelevant global impressions; exclude those campaigns from account-level reporting and check Path Reports when conversions drop [M]. The help page excerpts do not define "dynamic brand segments" further.
- The **daily spending limit** caps total account spend per day across all active campaigns, does not change ad performance, overrides campaign budgets, and ads resume the next day. You cannot request an increase; automated systems often manage it [M]. Worked example: a limit of $500 with three campaigns budgeted $300, $300 and $200 ($800 in total) stops all ads once account spend reaches $500 [I].
Sources: F1195, F1196, F993, F916, F992, F990, F991, F981, F1037, F1038, F1039, F1040, F1041

#### Landing pages, final URLs and deep links
- Final URLs replace destination URLs; you can no longer create or edit ads that use a destination URL. Redirects from the final URL must stay within the same domain; no short URLs that expand to a different page; no non-standard characters [M].
- Landing page layouts must not hide key elements; pop-ups or download banners must not cover essential information [M].
- A new landing page must be complete before an ad using it can be reviewed; do not link to it from the rest of the site before launch, and update robots.txt so search engines do not index it [M]. Submit ads several days ahead to have them reviewed by a set date; paused ads are reviewed like active ones [M].
- Deep links: App Links (Android) and Universal Links (iOS) are recommended; custom scheme links (yourapp://path) are allowed but not recommended; you may keep a third-party tool for other channels but must use App or Universal links for Google Ads. Create them only for pages with a clear equivalent in the app [M]. robots.txt must not block AdsBot-Google or AdsBot-Google-Mobile from the association files [M]. The Deep link validator reports errors and gives a shareable report for developers [M]. Google states that App Connect can lift conversion rates on average 2.8 times for app-landing clicks versus the mobile website [M].
Sources: F1234, F1235, F1236, F1237, F975, F1178, F1179, F1180, F1175, F1177, F1134, F1135, F1136, F1137, F1131, F1138, F1124

#### Enforcement that applies to every campaign
A warning is sent at least 7 days before suspending an account for trademark violations or other violations that lead to suspension [M]. Serious or repeated violations can lead to immediate suspension without notice, and if corrections are not made in time, product use may be denied or the account suspended [M]. Google may suspend an account that repeatedly submits unfounded appeals or takedown requests [M]. To fix a flagged ad or asset, hover over it in the Ads view and select Edit; after saving, it is reviewed again and its status shows on the Ads & assets page [M]. Ads and assets must be clear, easy to interact with and relevant; non-family-safe ads are not allowed in image, video and other non-text formats [M]. If call ads lose impressions to restrictions, Google suggests call assets instead [M].
Sources: F1255, F1336, F1341, F1342, F1032, F1056, F1057, F1253, F1254, F1001

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Policy overview and verification
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| [A] Google advisor answer (undated), unverified | Advertisers cannot target users based on interest in categories that are prohibited across Google's advertising network. | Try to build an audience around a prohibited category in a test account and see whether it is blocked. | Partly consistent: the platform says prohibited content cannot be advertised on the network, but no page found says this about interest targeting. |
| [A] Google advisor answer (undated), unverified | Identity verification requires uploading official registration documents and government-issued photo IDs to confirm the legal identity of an organization or personal profile. | Start the verification task in a test account and note which documents it asks for. | Partly consistent: the platform says individuals may be asked for a government ID and organizations for business registration documents, not both for everyone. |
| [A] Google advisor answer for Vietnam (undated), unverified | The legal name and address on your documents must match your payments profile exactly, character for character. | Submit documents with a small spelling difference and see whether the task rejects them. | No platform page found says "character for character". Pages say every document must show the same full name and that a business name must match the verified legal name or domain name exactly. |
| [S] Creator video via NotebookLM, undated (Google Ads Lead Form Assets) | Running lead form assets requires a good policy-compliance history without frequent disapprovals or policy violations. | Compare lead form asset availability in an account with recent disapprovals against a clean one. | Partly consistent: the platform requires a compliance history for HTML5 ad access and says it builds trust for spending limits; no page found says it for lead form assets. |

Sources: F117, F250, F251, F252

#### Lead forms and customer data (creator-video claims)
Claims from a video that quotes the platform; test each against the live policy and your account.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on lead form assets (date not given) | Lead form assets cannot be used in sensitive verticals, including sexually based accounts, alcohol promotion or sensitive healthcare accounts [S] | Try to add a lead form asset in an account in one of these verticals and see whether it is blocked | Partly supported: the platform's pages confirm sensitive verticals are limited for some assets, but no page seen lists lead form assets |
| Same video | Running lead form assets requires a valid company privacy policy URL [S] | Try to save a lead form with the URL field empty | Consistent with the platform's privacy policy requirements for data collection |
| Same video | Lead form terms must be accepted in account settings, promising honest data collection and no selling of user information [S] | Look for the terms acceptance in account settings before the first lead form | [M] A platform page states that you are prompted to review and accept the terms of service before a first lead form can go live ([source](https://support.google.com/google-ads/answer/16726130?hl=en)); it does not say where in account settings this happens or what the terms promise |

Sources: F595, F872, F873

#### Verification documents in Vietnam (AI-assistant answer)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant (date not given) | The documents you submit for advertiser verification must match whether your payments profile is set up as an Organization or an Individual [A] | Check the payments profile type, then compare it with the verification form before submitting | Partly supported: general verification pages exist but none seen is Vietnam-specific |

Sources: F750

#### Advertiser verification in Vietnam
These come from an answer by Google's AI advisor and are claims to check against the verification request link, not rules.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant [A], December 2026 | After identity verification, your legal name and country appear in the "About this ad" transparency panel. | Complete verification on a test account, then view an ad's panel. | No platform page found says this. |
| AI assistant [A] | Organizations in Vietnam: business registration document can be a Business Registration Certificate, Enterprise Registration Certificate or Investment Registration Certificate. | Compare with the document list in the verification request link. | Platform says the link lists accepted documents; no Vietnam list found, so only the main point is supported. |
| AI assistant [A] | Organizations in Vietnam: the authorized representative's ID can be a Citizen Identity Card, National ID Card, Passport or Driver's License. | Same. | No platform page found covers this. |
| AI assistant [A] | Individual accounts in Vietnam: accepted photo ID is a Citizen Identity Card, Passport, Driver's License or Permanent Resident Card. | Same. | Only the general point (accepted documents are listed in the link) is supported. |
| AI assistant [A] | Uploads must be full-color, high-resolution originals or scans; black-and-white copies and photocopies are rejected. | Upload a good scan, then a grayscale one, on a test account. | No platform page found covers this. |

Sources: F968, F969, F970, F971, F1380, F896

## 5. What is not known

- No page found says what each strike changes (how long a strike lasts, or what exactly it restricts); the pages state only a maximum of 3 strikes per policy.
- The pages do not explain why the "contact support" threshold for an ad under review is 2 business days on some pages and one week on another.
- No page found lists the two broad policy areas other than prohibited content and restricted content and features.
- Advertiser verification: the pages give 5 to 7 business days for status updates after documents are submitted and up to 5 business days for payment and identity document checks, but no page found says which applies when both are pending.
- No page found lists which countries or account types are currently required to complete advertiser verification; the pages say only that Google will require it and that a deadline appears in the account.
- No page found says the exact list of Advanced Verification verticals beyond the locksmith and garage door examples.
- The full list of sensitive interest categories and the full definitions of Housing, Employment and Consumer Finance are not printed beside the targeting rules in the pages seen. A platform page states that the Consumer Finance policy update widens Consumer Finance to also include Housing, Employment and Credit [M] ([source](https://support.google.com/google-ads/answer/9997419?hl=en)). The data-collection page gives only examples.
- Which age rule wins when 18, 13 and a country-specific age overlap is not stated in the pages seen.
- The pages do not explain why ZIP codes and sub-1 km radii are blocked for the access to opportunities categories.
- The Customer Match help page lists Exclusions both as open to all policy-compliant advertisers and as needing 90 days and more than USD 50,000 spend. The page wording disagrees, and the page does not resolve it.
- The sexual-content, sports lineup and generative AI rules come from general help pages as of December 2026; product-specific pages may differ.
- The free-domain email requirement is a pilot, and the list of sensitive actions can change without notice.
- No page seen says how restricted data processing is verified or audited, or what the penalty is for misconfiguring it.
- The Vietnam-specific verification claim, and the lead form claims above, have no matching platform page in the material seen.
- No platform page found lists, for Vietnam, the accepted verification documents; the only Vietnam document lists are AI assistant answers (see above).
- No platform page found describes any Vietnam-specific rule on consent, data processing, restricted categories or customer data upload. Vietnam appears only in the AI disclosure list and in Zalo message assets.
- Which AI-generated assets count as "certain" for the disclosure rule, and what exact wording a label needs in each region, is not stated on the pages found.
- A platform page states that if you change a segment's membership duration after it has members, the new duration applies to all current and future visitors or users on the segment [M] ([source](https://support.google.com/google-ads/answer/2472738?hl=en)). The other help page that suggests deleting and recreating the list is not reconciled with this.
- A platform page states that dynamic brand segments report impressions and views for the brand segment video in the main campaigns table and in Creator Partnerships, and that because Google is not involved in the payment between creators and advertisers, cost, budget and bidding strategy metrics in the campaigns table will be broken [M] ([source](https://support.google.com/google-ads/answer/16989030?hl=en)). Which campaigns they cover is still not known.
- The platform's page lists the countries for household income targeting. For Demand Gen campaigns (21 countries): Australia, Brazil, Canada, Colombia, Hong Kong, India, Indonesia, Israel, Japan, Malaysia, Mexico, New Zealand, Philippines, Russia, Singapore, South Korea, Taiwan, Thailand, United Arab Emirates, United States and Vietnam. For Display, Performance Max, Search and Video campaigns (20 countries): the same list without Russia [M] ([source](https://support.google.com/google-ads/answer/2580383?hl=en)).
- Chrome is considering a minimum eligibility threshold of 50 users in the last 7 days for the on-device auction; the page says this is not yet a confirmed setting [M]. Sources: F1043, F1044

## 6. Check yourself

1. An ad shows the status "Not eligible". Does this mean Google found a policy violation?
   **Answer:** No. Not eligible is a setup status: the campaign or ad group is paused, removed, ended, pending or incomplete. A policy ruling shows as Disapproved or Eligible (limited).
2. An ad is Eligible (limited) in one country and runs normally in another. Why?
   **Answer:** A policy label does not block serving where that policy does not apply. The ad is limited only in locations, ages or devices where a restriction applies, such as alcohol or gambling rules.
3. You fixed a disapproved ad and the appeal came back Failed. What should you do before appealing again?
   **Answer:** Do not keep resubmitting. Fix the ad and the landing page, then make a minor edit to the ad text or final URL and save, which forces a new crawl. Wait at least 24 hours between appeals, and remember each ad can be appealed at most 3 times.
4. Why should you avoid editing budgets, bids or ad text while an ad is "Under review"?
   **Answer:** Any change resets the review clock, and several changes during a review can restart the process. Asset group changes also trigger a new review and the group does not serve until it passes.
5. An advertiser has not completed advertiser verification. Name three consequences.
   **Answer:** Any three of: a daily spending limit can stay in place; a paused campaign cannot restart through verification; a placeholder globe icon shows instead of the business name and logo; features that require verification, such as message assets, are locked.
6. A US lender wants to run a consumer finance ad aimed at adults aged 25 to 34 in one ZIP code. What must change?
   **Answer:** Consumer finance is an access to opportunities category, so age and ZIP code targeting are blocked. Target a city, a country or a radius of at least 1 km, with no age, gender, marital or parental restriction, and remove advertiser-curated audiences.
7. Why can a customer list that was uploaded correctly still fail to reach everyone on it?
   **Answer:** Privacy rules, turned-off ads personalization and under-18 policies can stop Google personalizing ads for some users even if they are on a targeted list. The list also needs at least 100 active users to serve on Display, and stacking other targeting can shrink it below that.
8. A visitor in Germany clicks "reject" on your consent banner. What happens to that visitor's data in Google Ads?
   **Answer:** If no consent is recorded for purposes 3 and 4, Google does not use that visitor's events for ads personalization or remarketing lists. Without consent to Purpose 7, no conversion is recorded either.
9. What does restricted data processing change, and when does it apply?
   **Answer:** It makes Google limit the use of certain unique identifiers for US state privacy laws, from the point it is enabled. Adding users to remarketing lists becomes unavailable, and it can be set per user through the `restricted_data_processing` tag parameter. Deletion commitments apply backward only to data processed while it was on.
10. Does using the AI label setting mean your ad complies with a region's AI rules?
    **Answer:** No. The setting is a tool for adding the label, but it does not by itself guarantee compliance with any specific AI regulation, so you still check each jurisdiction's rule.

## 7. Connects to

- [02 — Signals](02-signals.md): consent decides which conversions and events Google may record, so a missing consent signal removes data the system learns from.
- [05 — Audiences](05-audiences.md): sensitive categories, minors, list size and membership limits change which audiences you can build and serve.
- [06 — Creative](06-creative.md): ad, asset and landing page rules, and AI label requirements, decide what passes review.
- [09 — App](09-app.md): app data collection, deep links and consent banners for app ads follow the rules in this module.
- [11 — Diagnostics](11-diagnostics.md): status labels, Policy manager and review times are the first checks when an ad does not serve.
