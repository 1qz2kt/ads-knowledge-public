# 05 — Audiences

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages)

**Where this sits:** This module explains who your ads can reach. It comes after campaign structure, where you pick the objective and set up ad groups, and before creative, catalog, measurement and policy, which all depend on who the ad is aimed at.
**Read first:** [01 — How delivery works](01-system-model.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Decide when to leave targeting broad and when a manual control is worth testing.
- Build a custom audience from a customer file, an engagement source or an app or website source, and avoid the mistakes that make it unusable.
- Create a lookalike audience from a seed audience and choose its size and its Omit or Contain setting.
- Exclude the right people (for example recent buyers) and keep an exclusion from expiring unnoticed.
- Recognise when housing, employment or credit rules and other policy limits take targeting options away.

## 1. The idea in plain words

Imagine you sell running shoes and you have one ad. Before it can appear, someone has to decide who should see it. You could write a long list: women aged 25 to 34, who like fitness, who live in these cities, who use this kind of phone. Each line you add makes the group smaller. A smaller group sounds precise, but it also means the system has fewer people to learn from, and it may stop showing your ad to someone who would have bought.

The platform's advice is to start the other way round: say very little and let its system find buyers. That is broad targeting. You then add controls only when you have a real reason, such as a legal age limit, and you test each control against the broad version to see if it really helps.

Sometimes you do know exactly who matters. You have a list of past customers, or people who watched your videos, or visitors who put something in a cart and left. TikTok lets you turn those people into saved groups called audiences. You can bring them back with a reminder ad, or you can leave them out so you stop paying to show "buy now" ads to people who already bought. You can also ask TikTok to find new people who look like your best customers.

Each of these tools has practical rules. A list must be big enough to match. Some groups take a day or two to build. Groups can expire if you forget about them, and an expired group is simply ignored, which can quietly turn a careful retargeting ad into a broad one. Some products and some ad types, such as housing, jobs and credit, lose many targeting options by design, to prevent unfair treatment.

A beginner should care because audience choices decide who pays for your ad, who is left out, and whether your ad is allowed to run. Learn the few rules here and you can set up targeting in a way that is simple, testable and safe.

### Key terms used in this module

- [**targeting**](14-glossary.md#targeting): the choices that decide which people may see an ad. The platform describes it as delivering ads to specific people based on demographics, audience, interests and behaviors, device and smart targeting, set at the ad group level. [M]
- [**audience**](14-glossary.md#audience): a saved group of people you can include in, or remove from, your targeting. [M]
- [**automatic targeting**](14-glossary.md#automatic-targeting): the system, not you, chooses targeting settings based on what you provide. Upgraded Smart+ campaigns use it by default. [M]
- [**audience control**](14-glossary.md#audience-control): an account-level guardrail that applies to new ads, fixing things such as location, minimum age, languages and an exclude audience while the system chooses the rest. [M]
- [**custom audience**](14-glossary.md#custom-audience): an audience built from people who already have some relationship with you, using your own data or their actions on TikTok, not from interests. [M]
- [**customer file**](14-glossary.md#customer-file): a list of identifiers (emails, phone numbers or mobile device IDs) that you upload so TikTok can match them to its users. [M] and [I]
- [**lookalike audience**](14-glossary.md#lookalike-audience): a group of people who resemble the people in a source audience, found by TikTok's system. It needs a seed of at least 1,000 users. [M]
- [**seed audience**](14-glossary.md#seed-audience): the custom audience you feed in as the source for a lookalike, such as past purchasers. [M]
- [**exclusion**](14-glossary.md#exclusion): a rule that removes people from the audience an ad group can reach, for example current customers from a prospecting ad group. [I]
- [**retargeting**](14-glossary.md#retargeting): advertising to people who already did something (visited your site, added to cart, used your app) to bring them back. [I]
- [**prospecting**](14-glossary.md#prospecting): advertising to people who have not yet bought or interacted with you, to find new customers. [I]
- [**retention window**](14-glossary.md#retention-window): how far back the system counts a person's action when deciding whether they belong in an audience, also called a lookback window. [I]
- [**Smart Targeting**](14-glossary.md#smart-targeting): a toggle that starts with your exact targeting and, if performance declines, expands it using only the variables you enabled. It never expands age, gender or excluded audiences. [M]
- [**catalog ad**](14-glossary.md#catalog-ad): an ad built automatically from the rows of a product catalog you upload. [I]
- [**Smart+ Catalog**](14-glossary.md#smart-plus-catalog): a catalog campaign where the platform chooses the products and creatives shown to each person. [M] and [I]
- [**mobile measurement partner (MMP)**](14-glossary.md#mmp): a third-party service that records what people do in your app after an ad click and reports it back to the platform. [M]
- [**special ad category**](14-glossary.md#special-ad-category): a label applied to campaigns offering housing, employment or credit to users in the US or Canada, which removes restricted targeting options. [M]

## 2. Mechanics

### 2.1 How TikTok finds people: targeting levers

#### What targeting is, and the two ways to use it
**Targeting** ([**targeting**](14-glossary.md#targeting)) is the set of choices that tells the ad system which people may be shown an ad. The platform's help pages describe it as delivering ads to specific people based on demographics (age, gender, language), audience, advanced targeting (interests and behaviors), device type and smart targeting [M]. An **audience** ([**audience**](14-glossary.md#audience)) is a saved group of people that you can include in, or remove from, that targeting. You set targeting at the ad group level, which is the level below the campaign where you choose who sees the ad, what it optimizes for and what it costs [M].

There are two ways to use the levers:

- **Broad targeting** leaves the targeting options blank and lets the delivery algorithm find likely customers [M]. TikTok recommends that every advertiser start here and says it is the most effective solution for most advertisers, because it gives its machine-learning systems the most room to optimize delivery [M].
- **Manual (narrower) targeting** restricts who can see the ad using the levers in the table below. TikTok says that even advertisers who use advanced targeting should re-test to confirm it beats broad targeting, and that each targeting refinement should be validated against a broad baseline [M].

In TikTok's own terminology, a "fairly broad" audience is one that includes over 80% of the potential users in a country [M]. The Audience Size Estimation tool (see below) shows a "Fairly Broad" indicator when the estimate is large [M].

#### Why broad is the default recommendation
The platform's published reasoning is that the ad system learns from conversions and picks people itself, so restricting the pool in advance removes candidates the system might have found. Narrow audiences also make delivery harder and performance less stable [M]. A very narrow audience may keep an ad group from exiting the learning phase (the period at the start of an ad group when the system is still calibrating delivery) and raises the risk of creative fatigue, meaning people see the same ad too often [M].

TikTok cites its own numbers for this. In testing it describes as Q2 2023, fairly broad audiences had 15% lower cost per acquisition (CPA, the average spend per conversion) and a 20% higher conversion rate than narrower audiences [M]. Worked example of what that means, using made-up round numbers: if a narrow audience gave a CPA of $20.00 and a 2.0% conversion rate, the same budget on a fairly broad audience would on average give a CPA of $17.00 (20.00 × 0.85) and a 2.4% conversion rate (2.0% × 1.2) [I]. The platform presents these as averages; no page found gives a sample size, vertical or confidence range.

#### The levers
| Lever | What it does | Notes and limits |
|---|---|---|
| Location | Limits where people are | Available options differ by market (see 2.4) [M] |
| Demographics: age, gender, language | Limits by who the person is | Smart Targeting never expands age, gender or excluded audiences [M] |
| Audiences: custom, lookalike, saved | Include or exclude specific groups of people | A selected pre-built shortcut audience is saved in Audience Manager for later campaigns [M] |
| Interests and behaviors (advanced targeting) | Limit to people whose viewing or interaction patterns match categories | Recommended with Smart Targeting turned on [M] |
| Device (operating system, device model, connection type, carrier) | Limit by device | Saved Audiences can store these settings [M] |
| Smart Targeting | Starts from your exact targeting and expands it if performance declines, using only variables you enabled | See below [M] |
| Placement | Where the ad can appear | Automatic placement across several placements widens your available audience; Select Placement limits ads to one placement [M] |

#### How levers combine: OR inside a dimension, AND across dimensions
Selections inside one targeting dimension are combined with OR logic, and selections across different dimensions are combined with AND logic, so a person must satisfy every dimension you filled in [M]. Worked example: you choose interests "fitness" and "cooking" and age 25–34 [I]. A person aged 29 who likes only cooking qualifies, because interests are one dimension (fitness OR cooking) and age is another that must also hold. A person aged 41 who likes both does not qualify. Each extra dimension therefore removes people and can only shrink the audience [I].

#### Smart Targeting
**Smart Targeting** is a toggle that starts delivery with your exact targeting and, if performance declines, expands the targeting using only the variables you enabled [M]. It never expands age, gender or excluded audiences [M]. TikTok states it reduces CPA and ad fatigue for most advertisers and that on average it improves CPA by 5% for web conversion advertisers [M]. If your current CPA is $20.00, a 5% improvement is $19.00 [I]. TikTok recommends turning it on whenever you use Audiences or Interests and Behavior targeting, and says the toggle (called the smart audience toggle in one page) keeps performance stable automatically [M]. Among top-spending advertisers, over 50% of ad spend uses audiences in targeting [M], so manual audiences remain common even though broad is the starting recommendation. TikTok's Test with TikTok program is described as a way to run structured A/B audience tests [M].

#### Estimating audience size
The Audience Size Estimation tool shows the size of the audience for your targeting [M]. It is based on your targeting, the selected placements and people shown ads in TikTok apps over the past 30 days [M]. It counts user accounts, so it should not be used to measure population [M]. It excludes users under 18, although ads may still be delivered to people under 18 [M]. A custom audience created or modified within the last 24 hours may make the estimate inaccurate [M]. The "Fairly Broad" indicator means the estimate is large, so you may need more criteria if you want targeted delivery [M].

#### Supporting tools
- **Targeting Recommendation** suggests interest categories by analysing similar ad groups from similar advertisers and your own existing ad groups [M]. It needs the targeting country or region to be set and an account that is not brand new, may not appear where the market has too little industry data, and does not appear on an ad group that has already been edited [M]. You enable it under Ad Group, Targeting, Interest & Behavior after choosing a location, and Select All adds every recommended category to your targeted interests [M]. It is not shown for Special Ad Category ads (see 2.10) [M].
- **Audience Insights** is opened from Analytics in TikTok Ads Manager and covers TikTok users active in the last 30 days, using paid and organic data [M]. It has overview, engagement, interests and audience overlap views [M]. The Overview tab is a high-level snapshot of demographics, behaviors and interests, the Interests tab shows the top 10 hashtags and top ad interest categories, and filters sit in the Define Audience panel on the left of Reporting [M]. Audience overlap compares up to four audiences against a comparison audience [M]. Choosing a custom audience in Audience Insights turns off all other filters [M]. TikTok advises testing non-traditional interest categories that Audience Insights surfaces, not only your usual target [M]. Its estimates are not guaranteed results [M], and as of December 2026 the navigation guide says the tool is in testing and not available to all users or markets [M].
- **Saved Audience** stores a targeting combination so you can reuse it: build the audience in the Audience Targeting step and click Save new audience [M]. It can store location, languages, gender, age, interests and behaviors, operating system and versions, device model, connection type, carriers, and custom audience inclusions and exclusions [M]. The limit is 100 saved audiences [M]. If a Saved Audience cannot be applied fully or partly, the likely cause is a conflict with the campaign objective, and unavailable elements (some interests and hashtags) prevent the settings being saved to new ad groups [M]. Editing a Saved Audience after importing it makes it a new audience, and its ad group details no longer appear under the original [M].
- **Shortcut audiences**: pre-created audiences carry a Trending tag, can be included or excluded from the campaign drop-down and apply instantly when selected [M]. The list depends on the selected objective and on whether you are including or excluding [M]. When several event types exist, the shortcut uses the source with the highest event volume [M].

#### Common mistakes
- Stacking many dimensions at once, which multiplies the AND restriction and shrinks reach [I], against the platform's advice to avoid narrow targeting and use it only for a specific need, such as a few zip codes, or after testing has validated it [M].
- Assuming Audience Size Estimation is a count of real people [M].
- Skipping the broad baseline, so there is nothing to show the narrow setup is better [M].

Sources: F1–F11, F13, F14, F15, F16, F17–F19, F20–F24, F26–F28, F33, F35, F37–F40, F43–F45, F47, F69–F73, F96, F123, F124, F126, F127, F131–F135, F138, F139, F60, F157, F200, F206, F207, F208, F209, F210, F219, F224, F226, F299, F392, F406

### 2.2 Audience controls and automatic targeting

#### Automatic targeting versus custom targeting
**Automatic targeting** ([**automatic targeting**](14-glossary.md#automatic-targeting)) means the system, not you, chooses targeting settings based on what you provide. Upgraded Smart+ campaigns (the automated campaign type) use automatic targeting by default, and with a Smart+ campaign the system selects targeting settings automatically from what you supply [M]. Automatic targeting comes in two forms, and a third option, custom targeting, hands control back to you:

| Option | What you can set | Audience expansion |
|---|---|---|
| Automatic Targeting with **Audience Controls** | Location, a minimum age of 18 to 25, languages, and an exclude audience | Set to NO [M] |
| Automatic Targeting with Audience Suggestions | Age 25–55+, gender, an included audience, and interests and behaviors | Set to YES [M] |
| Custom targeting | Location, age 13–55+, gender, languages, include and exclude audiences, interests and behavior, spending power, household income and device settings | You control targeting; TikTok warns that switching to custom may limit delivery and affect campaign performance [M] |

Audience expansion means letting the system go beyond your stated audience to find similar people. With Audience Controls it is off, which is how the guardrails stay firm: the system optimizes freely inside the limits you set [M] and [I]. A Special Ad Category campaign (housing, employment or credit in the US and Canada, see 2.10) cannot use automatic targeting at all [M].

#### Audience Controls
An **audience control** ([**audience control**](14-glossary.md#audience-control)) is an account-level guardrail that applies to new ads: it fixes things the system must respect even when it chooses the rest. It is configured in one place and prefills new ads.

Steps to set it up:
1. Make sure you have Edit permission on the ads; read-only accounts can view Audience Controls but not change them [M].
2. Open the Tools tab and find Audience Controls under the Settings section [M].
3. Choose the location, either one country or several [M].
4. Choose the minimum age, which can be 18 or 25 [M].
5. Choose languages, and optionally Custom or Lookalike audiences to exclude [M].
6. Create a campaign. New ads pre-fill the location inclusion and the account-level audience exclusion from these settings [M], and by default the age range below your minimum age is deselected [M]. Worked example: with a minimum age of 25, the 18–24 range starts unselected on every new ad [I].
7. You may override these prefilled settings during campaign creation. Editing audience settings there goes beyond Audience Controls and triggers a notice [M].

Decision it drives: Audience Controls lets you protect against waste you know about (for example, existing customers via an exclude audience, or an age band you cannot sell to) while keeping the rest of delivery automatic [I].

#### What the system still decides
Even with your targeting set, the system chooses which ad to show to which person. TikTok advises creating 2 to 5 ads per ad group so it can find the best ad for each audience, and updating ad group creative at least monthly, ideally every one to two weeks [M]. Reducing the number of creatives can limit the system's ability to optimize [M]. Automatic placement is also a choice the system makes, and it widens the audience available [M].

#### Common mistakes
- Treating Audience Controls as a way to fully narrow delivery. It is a guardrail layer on automatic targeting [M] and [I].
- Changing settings in campaign creation and not noticing the notice that you have gone beyond the account-level controls [M].
- Using custom targeting by default, which TikTok warns can limit delivery [M].

Sources: F12, F16, F26, F51, F99, F100, F102, F108–F114, F116, F128, F129, F148, F190, F191, F402, F417

### 2.3 Demographic, interest and behavior targeting

#### The three families of manual options
When you choose custom targeting (or use Audience Suggestions, see 2.2), you pick from three families of options.

**Demographics.** Age, gender and language. Custom targeting offers ages 13–55+, while Audience Controls limits the minimum age to 18 or 25 and Audience Suggestions starts at 25–55+ [M]. Smart Targeting never expands age or gender [M]. The audience size estimate ignores users under 18, although ads may still reach them [M], so a small estimate does not prove under-18s are excluded unless you set an age floor [I].

**Interests and behaviors.** Categories describing what people watch and do on TikTok. Audience Insights shows the top ad interest categories for your audience, and TikTok advises testing non-traditional categories it surfaces and not using the bottom 10 categories as creative themes [M]. Interest keywords and hashtag targeting exist as options but are restricted for Special Ad Category ads [M]. Targeting Recommendation (2.1) can fill interests for you [M].

**Spending power, household income and device.** Custom targeting also exposes spending power and household income, plus device settings: operating system and versions, device model, connection type and carriers [M].

#### Options by campaign type
Which of these levers you see depends on the ad group type. The help pages list the following (as of December 2026):

| Ad group type | Targeting offered | Optimization goals listed |
|---|---|---|
| Website conversions | Custom or automatic targeting; demographics; custom and lookalike audiences; targeting expansion; interests and behaviors; device [M] | Click and Conversion Value [M] |
| App install | Custom and automatic targeting; demographics; custom and lookalike audiences; interests and behaviors; targeting expansion; device [M] | Click, Install, AEO In-App Event (AEO: app event optimization, which optimizes for a specific action inside the app), and Value [M] |
| App retargeting | Custom retargeting audiences; demographics; interests and behaviors; device [M] | AEO In-App Event and Value [M] |

For the other objectives, no table of this kind was found in the help pages reviewed.

**Targeting expansion** appears in website and app-install ad groups. It is the setting that lets the system go beyond your chosen interests and behaviors, in the same way Smart Targeting does (see 2.1) [I].

#### Limits that change the options
- A Special Ad Category (housing, employment or credit ads in the US and Canada, covered fully in 2.10) removes automatic targeting, lookalike audiences, device price targeting and targeting recommendations, limits interest targeting, and bars interest keywords and hashtag targeting [M]. In the US and Canada such ads cannot target by age, gender, zip code, or marital or parental status [M].
- Some products require age targeting. The policy update pages listed below each say the ads must be age-targeted to the appropriate audience; the help pages (titled by month in 2026) do not state the age in the lines reviewed, except where noted:

| Product or service | Where the rule applies | Policy update page |
|---|---|---|
| Live Chat App ads | Not stated | June 2026 adult content [M] |
| Alcohol-establishment ads | "These markets" listed on the page | July 2026 [M] |
| Alcohol ads | Azerbaijan | August 2026 [M] |
| Infant formula | Azerbaijan; must target users aged 18 and over | June 2026 [M] |
| Contraceptives | Sri Lanka | May 2026 [M] |
| Cosmetic surgery | Not stated | March 2026 [M] |
| Crypto mining devices | Not stated | July 2026 [M] |
| FX services | France | July 2026 [M] |
| Digital currency advisory | Not stated | June 2026 [M] |
| Horoscope and fortune-telling | "These markets" listed on the page | July 2026 [M] |
| Investment consultation or advice | Not stated | July 2026 [M] |
| Passive lottery | Brazil | August 2026 [M] |
| Online casino | Not stated | July 2026 [M] |
| Online gambling, fantasy sports and rewarded gaming | Not stated; in Kenya and Nigeria these gambling categories also need permission through a TikTok sales representative | July 2026 [M] |
| Rewarded gaming | Not stated | June 2026 [M] |
| Social casino | Guatemala | June 2026 [M] |
| Precious metals trading | Not stated | August 2026 [M] |
| Prediction markets and event contracts | Not stated | July 2026 [M] |
| Weight management supplements | Not stated | July 2026 [M] |

The same policy updates also opened some markets. Dating app ads are newly allowed in Algeria, Bangladesh, Egypt, Pakistan, Turkey and the UAE, alcohol-related establishment ads in KH, PH, SG, LK and VN (country codes as written on the page), and precious metals trading ads in France, Italy, Germany and the UK, each subject to strict policy compliance [M]. Alcohol-establishment ads must show disclaimers and follow local law, and precious metals ads must follow disclosure and disclaimer requirements where required [M].

#### Decision and common mistakes
Decision: begin with demographics only where the product or law demands it (for example an age floor), and add interests or behaviors only as a tested hypothesis against broad [M] and [I]. Common mistakes: using a lever the objective does not offer, expecting automatic targeting to survive in a Special Ad Category, and forgetting the age requirement for regulated products [M] and [I].

Sources: F123, F126, F128, F129, F132–F134, F138, F144, F152, F153, F154, F155, F156, F116, F59, F60, F355, F327, F160–F179, F281–F285

### 2.4 Location targeting

#### What you can choose
Location targeting limits delivery to places such as countries, regions, cities and, where available, zip codes [M]. Available options differ by market, and some are not available in every country or region [M]. You can target up to 3,000 location selections at a time per ad group, where available [M]. Locations and zip codes cannot be excluded from location targeting [M]. In Audience Controls, location can be one country or several, and new ads pre-fill the location from it [M].

Zip code targeting is meant for places more granular than a DMA (a regional market unit; the help page does not define it) or a city, such as part of a city [M]. Zip code + 4 (the nine-digit US code) is not supported, and uploading it produces an error [M]. Targeting small areas or sets of zip codes can lower impressions and clicks and may raise CPA [M]. Worked example: if you serve a bakery that delivers within a small neighbourhood, restricting to the 12 zip codes covering it can be right, but the smaller pool means the system has fewer people to learn from, so expect fewer impressions than a city-wide setting and test CPA against it [I].

#### When to use manual location
TikTok says manual location controls fit a business that operates only in a specific geographic area, so messages and offers can be tailored to those places [M]. Otherwise broad (country-level) location is consistent with its general advice [M]. Targeting Recommendation appears only after you pick a location [M].

#### Accuracy and legal limits
- Location delivery and accuracy are not guaranteed in every situation because signals vary [M].
- Advertisers must comply with all laws and rules in the markets they target, including regional advertising codes. For EU markets the help pages list a regional self-regulatory code per country, to follow in addition to local regulations [M]. For regional nuances of ad policy, TikTok tells advertisers to work with their TikTok representative [M].
- For Special Ad Category ads, age targeting is limited to 18+ only, and gender and zip code targeting are not allowed [M]. Some advertisers may be subject to the Housing, Employment, and Credit ad policy [M].
- Store Visits tracking (measuring visits to physical stores) requires the third-party partner Foursquare, available only in the US and Canada [M].

Common mistakes: trying to exclude a city (not possible), uploading zip+4 codes, and choosing very small zip sets without budget to match [M] and [I].

Sources: F22, F70, F61, F62, F159, F187, F190–F191, F192, F193, F194, F195–F199, F200, F201, F266

### 2.5 Custom audiences from customer files

#### What a custom audience and a customer file are
A **custom audience** ([**custom audience**](14-glossary.md#custom-audience)) is an audience you build from people who already have some relationship with you, using your own data or their actions on TikTok, rather than from interests. TikTok lists these sources: Customer File, Engagement, App Activity, Website Traffic, Lead Generation, Business Account Audience, Shop Activity, Challenge and Premium Audience [M]. You can create custom audiences in TikTok Ads Manager or through APIs (programmatic interfaces) [M]. Engagement, app and website sources are covered in 2.6.

A **customer file** ([**customer file**](14-glossary.md#customer-file)) is a list of people you hold identifiers for (email addresses, phone numbers or mobile device IDs) that you upload so TikTok can match them to its users. Typical uses are retargeting existing customers, or excluding them from prospecting (2.8) [I].

#### Why matching works the way it does
TikTok compares the identifiers you upload to identifiers of its users. Only people it can match, and who are opted in, become part of the audience [M]. That is why list quality and format drive the result: TikTok says following the Custom Audience format is critical to reach the match rates needed [M]. Once the audience is generated, the uploaded file is promptly deleted [M]. The identifier values are hashed (turned into a fixed code by a one-way function so the raw value is not exposed) before matching [M].

#### File requirements
| Requirement | Detail |
|---|---|
| Format | .csv or .txt [M] |
| Size | Under 1 GB [M] |
| Minimum entries | At least 1,000 [M] |
| Header row | Required, naming the identifier type: Email, Phone or MAID (MAID: mobile advertiser ID, the device-level advertising ID) [M] |
| Layout | Each ID on its own line [M]; one page also allows IDs separated by commas [M]. If a file holds several ID types, a header can appear at most 3 times [M] |
| Device IDs | IDFA and GAID (the Apple and Google device advertising IDs) can sit in the same file, one entry per line, if capitalization is consistent [M] |
| Hashing | TikTok accepts hashed and original (unhashed) values; original values are hashed automatically [M]. Supported encryption is MD5 and SHA256, and text must be all uppercase or all lowercase before encryption [M] |
| Phone numbers | E164 format, which is a plus sign, country code and number, and SHA 256 hashing; forms without the plus or country code are also supported [M] |
| Reach | A customer-file audience can only reach opted-in people [M] |

An illustration of E164 [I]: a number written as +15551234567 has the plus sign, a country code of 1 and then the national number; it is a made-up example, not a real contact.

#### From upload to usable audience
1. Prepare the file with a header row and one identifier per line (table above) [M].
2. Upload it in TikTok Ads Manager [M]. A customer-file audience can take 24–48 hours to generate [M].
3. TikTok matches the records, then generates the audience and deletes the file [M].
4. The audience becomes available only if at least 1,000 identifiers matched platform users [M]. A custom audience must have 1,000 matched users before it can be used in an ad group [M].
5. Apply it to an ad group as an include or exclude audience [M].

**Match rate arithmetic.** Because 1,000 entries is the file minimum and 1,000 matches is the usage minimum, a file can pass upload and still be useless. Worked example [I]: a file of 2,000 emails with a 40% match rate gives 800 matched users, below 1,000, so the audience is unusable; the same match rate with 3,000 emails gives 1,200 and works. Including phone and email values together can raise match rates for iOS 14.5 and above opt-in traffic [M]. A column-mapping mistake during upload is a possible cause of a small match (see hypotheses below).

#### Managing a customer-file audience
- **Add data** uploads a file and adds only new records; **Replace data** overwrites the audience data and keeps the same audience ID; **Remove data** uploads a file and removes only existing records [M].
- An uploaded list takes 24–48 hours to become usable [M].
- **Auto-refresh**: with it on, a custom audience adds the latest user data once a day, not continuously [M]. It can be turned on only when the audience is first created, and cannot be switched on or off afterwards; a new audience is needed to change it [M]. It may not be available for audiences under 1,000 people [M]. Some sources default it on (website traffic audiences, and audiences created with the Reach and Frequency option) [M].
- You can find expired audiences by filtering Audience Status to Expired [M].

#### Expiry
An audience can expire, which then removes it from use. An expired audience shows unavailable status and an audience size of 0 [M]. The help pages state the rule in more than one way: an audience expires only if it has had no qualifying modification in the last 12 months, or only if it was not applied to any active ad group in that period, and it is expired only when all the expiration criteria are met [M].

For customer-file audiences, adding, replacing or removing records, renaming, and applying to an ad group all count as modifications [M]. An audience shows "About to Expire" when 60 days or less remain before its expiration date, and the label can take up to 24 hours to update after a modification [M]. If an expired audience is attached to an ad group that goes live later, targeting ignores it and delivery runs as if no audience had been applied [M], which can quietly turn a retargeting ad group into a broad one [I]. An expired audience can only be deleted; it cannot be edited, used for lookalikes, applied or shared [M]. Renaming an audience captured from an annual event counts as a modification and so lets it be reused for anniversary campaigns [M].

#### Sharing audiences
- Sharing between ad accounts in one Business Center (the TikTok for Business hub that owns ad accounts) is on by default [M]. Ad accounts must be in the same Business Center, and the recipient ad account needs operator or admin access to it [M].
- To share: open Audience Manager, use the 3-dot menu next to the audience name under Tools and choose Share, then enter the recipient's ad account ID [M]. Custom or Lookalike audiences can be shared only with specified ad accounts inside the same Business Center [M].
- Sharing outside one Business Center is limited to allowlisted customers and some accounts that meet the managed-accounts program requirements, and may not be available to your account yet [M]. Audiences from suspended ad accounts cannot be shared [M].
- A recipient can only add the shared audience to ad groups; they cannot add, remove, replace, rename, edit, update or re-share its contents [M]. Renaming by the owner also renames the recipient's copy [M]. Both sides can delete a shared audience, but it must first be disconnected from its ad group [M]. Only the owner can stop sharing, create a lookalike from it and refresh a lookalike [M].

#### Custom Audience Enhancement (CAE)
**Custom Audience Enhancement** adds users to a custom audience without making it larger than the seed audience size [M]. It is recommended for Website Conversions, App Promotion and Lead Gen objectives [M]. In TikTok's backend tests, enhanced audiences averaged a 28% reach increase and 4% lower CPA [M]. Worked example [I]: a 100,000-person audience would reach about 128,000 and a $20.00 CPA would fall to about $19.20.

To test it, TikTok recommends a 15-day campaign duration and a budget of at least $4,500 per ad group, which works out to about $300 per day [I]. The test group must include the Enhanced audience; the control group should use Broad targeting or a custom audience that does not include the enhanced audience; the creative should be a proven past tactic and cannot be edited after launch [M].

#### Partner audiences, estimates and legal terms
Audience data partners each have their own onboarding, targeting and placement options; after TikTok receives the partner data the audiences appear in the audience library [M]. Custom audience estimates depend on opt-in status, age and location [M]. Advertisers may not wrongfully target or exclude users based on protected categories, including through custom audiences, and are responsible for lawful use of TikTok tools [M]. Data-protection laws such as GDPR, LGPD, CCPA and US state laws are handled by supplemental Jurisdiction-Specific Terms; under the Customer File terms TikTok acts only as a processor under GDPR, and as a service provider or processor under US state laws where permitted [M].

Common mistakes: uploading fewer than 1,000 rows, a missing header, mixed capitalization before hashing, expecting live updates from auto-refresh (it is daily), assuming the file stays on TikTok (it is deleted after matching), and leaving an audience unused until it expires [M] and [I].

Sources: F36, F141, F188, F189, F213–F218, F220–F223, F224, F225, F227–F230, F231–F236, F237–F247, F252–F262, F263, F265, F267–F271, F272, F273, F274–F280, F353, F354, F423, F58, F63–F67, F118, F136, F137, F151, F105, F343

### 2.6 Engagement and app audiences

#### Retention windows
A **retention window** ([**retention window**](14-glossary.md#retention-window)), also called a lookback window, is how far back the system counts a person's action when deciding whether they belong in the audience. A person who watched your video 20 days ago is inside a 30-day window and outside a 14-day window [I]. Shorter windows give a smaller, more recent audience; longer ones give a bigger, older one [I]. As of December 2026 the help pages give these choices:

| Audience source | Actions you can build from | Windows |
|---|---|---|
| Video Ads (your own ads) | Clicks, impressions, and video views at 2 seconds, 6 seconds, 25%, 50%, 75% and 100% [M] | 7, 14, 30, 60, 90 or 180 days [M] |
| Public organic videos | 2-second and 6-second views, view at 100%, and engagement (like, share, comment) [M] | 7, 14 or 30 days; other windows need a request form [M] |
| LIVE videos | Views and engagement (like, share, comment) [M] | 7, 14 or 30 days; other windows need a request form [M] |
| Shop Activity | Shop actions set by the audience rules [M] | Within the last 7, 14, 30, 60, 90 or 180 days [M] |
| Website Traffic | Event type chosen under Include, from a pixel [M] | Chosen as the time period; the official pages reviewed do not list the allowed values |
| App Activity | Events by app ID or name [M] | Not listed in the pages reviewed |

#### Engagement audiences
An engagement audience collects people who interacted with your TikTok content or ads.
- Before building from LIVE or organic content, the TikTok account must be linked to your TikTok Ads Manager account; if linking through a Business Center, the ad account that creates the audience must be linked to that same Business Center [M].
- A video-based engagement audience takes one TikTok account at a time, and up to 50 videos [M].
- It can take 24 to 48 hours to generate and needs at least 1,000 people to be targeted in an ad group [M].
- Auto-refresh is on by default for audiences created with the Reach and Frequency option [M].
- The Pangle placement (an ad network placement the help pages list alongside TikTok) supports only audiences built from clicks and impressions, not video views [M].
- To remove people, enter an engagement type, time period and Ad Group ID under Exclude People [M].

#### Website Traffic audiences
These collect people who took actions on your website, tracked by the TikTok Pixel (a snippet of code you place on your site to report visitor actions). Before creating one you must set up the pixel and define the event to track [M]. Under Include you choose event type, time period and pixel; you can create by pixel ID or name from attributed and non-attributed events, and filter further by specific URLs or pixel event parameters [M]. **Exclude People** removes users matching an event type and time period [M]. The auto-refresh toggle is on by default for website traffic audiences [M]. Advanced Matching can expand Website Traffic audiences to include visitors who did and did not engage with the ad, immediately on implementation [M]. TikTok Ad Network placement supports only audiences from Attributed Events, not unattributed event data [M].

**Attribution windows.** An attribution window is the period after a click or view during which a conversion is credited to the ad. With Advanced Matching on web it is 7 days post-click and 1 day post-view; without Advanced Matching the standard web window is 1 day post-click [M]. Customized or expanded windows are not yet available; the page tells you to contact your account manager [M]. Worked example [I]: with Advanced Matching, a purchase 5 days after a click is counted, but a purchase 2 days after only viewing is not; without it, a purchase 3 days after a click is not counted.

#### Pixel, data connections and website scanning
A data connection links a source of events to your account. The three types are Web, App and Offline, and only one data source can be connected at a time during setup [M]. Data connections can create custom audiences from user actions, re-engage visitors and build lookalikes [M]. The TikTok Pixel also scans keywords on a public website, but only if it is installed, to classify content and match ads [M]; it follows the robots exclusion standard, so update your robots protocol to exclude areas you do not want scanned [M].

#### App Activity audiences
App Activity audiences are built from in-app events by app ID or name, from attributed events and, once set up, from non-attributed events [M]. You must define the app signal strategy as either MMP (mobile measurement partner, a third-party service that attributes installs and in-app events) or eAPI (the Events API, a server-to-server way to send events), and set up attribution with your MMP and the correct settings for iOS and for Android before launch [M]. For re-engagement, the in-activity window is the time a person must be away from the app before being re-attributed; Adjust and Branch default to 7 days [M]. Re-engagement attribution windows must match your campaign attribution settings, and TikTok says to set the app re-engagement window to 30 days [M]. The pixel chosen in the dropdown is the data connection for website events [M].

#### Shop Activity audiences
A Shop Activity audience is built from TikTok Shop behaviour. It requires a set-up TikTok Shop, TikTok Shop access to the shop and Ad Account access to the advertising account [M]. **Broaden** includes people matching any one of your rules; **Narrow** includes only people matching all of them [M]. Audience enhancement adds more users identified by a machine-learning model to increase matched size [M]. Autorefresh is recommended and refreshes the audience automatically [M]. It can be set for Reach and Frequency campaigns, appears in Audience Manager once saved, and can be the source for a lookalike [M].

Common mistakes: expecting a window outside the lists above (organic and LIVE videos only offer 7, 14, 30 without a request), picking video-view actions for a Pangle placement, and forgetting that an audience under 1,000 people cannot be targeted [M] and [I].

Sources: F36, F81, F121, F140, F143, F211, F212, F220, F248–F252, F294, F295, F297, F298, F300–F302, F303–F309, F310–F316, F318–F320, F332, F333, F334, F352, F369, F370, F48–F50, F107, F263, F408, F381, F382, F306, F312

### 2.7 Lookalike audiences

#### What a lookalike is
A **lookalike audience** ([**lookalike audience**](14-glossary.md#lookalike-audience)) is a group of people who resemble the people in a source audience, found by TikTok's system. The source is called the **seed audience** ([**seed audience**](14-glossary.md#seed-audience)): the custom audience you feed in, such as past purchasers. TikTok recommends broad lookalike audiences as the most effective choice for most advertisers [M]. The seed must have at least 1,000 users [M]. Besides customer files, you can build one from a Shop Activity audience to reach people similar to your customers [M], and data connections can also feed lookalikes [M].

#### Size options
There are three size options: Narrow, Balanced and Broad [M]. Narrow is smaller than Balanced or Broad but matches the seed more closely [M]. The size depends on the user base of the market you specify and on the scale you choose [M]. The help pages reviewed do not publish the percentages behind each option (see evidence below for a third-party figure).

#### Steps to create one
1. In TikTok Ads Manager open the Tools tab, then Audience Manager [M].
2. Choose the source custom audience (at least 1,000 users) [M].
3. Choose the location. Use the same location as the source audience [M].
4. Choose whether to include Android users, iOS users or both [M]. To increase app installs, create a separate lookalike for each operating system [M]. For website conversions that do not specify an operating system, use all systems and not Android or iOS alone [M].
5. Choose the size: Narrow, Balanced or Broad [M].
6. Choose **Omit** or **Contain**. Omit excludes the source custom audience, so ads show only to the lookalike. Contain includes the source, so ads show to both the lookalike and the custom audience [M]. Worked example [I]: seed of 5,000 existing customers; with Omit, those 5,000 will not be shown a prospecting ad, with Contain they can be.
7. Wait: lookalike audiences are usually created within 24–48 hours [M]. You can create up to 400 lookalike audience groups from the same custom audience source [M].

#### Managing it
- One available lookalike can be connected to multiple ad groups; the pages also say multiple lookalike audiences cannot be added to multiple ad groups [M]. A lookalike connected to an ad group can be disconnected at any time [M].
- A lookalike applied to an active ad group is auto-refreshed twice a week [M]. You can also refresh it manually without changing its size or delaying the auto-refresh schedule [M]. Only the owner can refresh it [M].
- If the source audience is deleted, the lookalike cannot refresh and must be recreated [M].
- Rename, refresh, apply to an ad group, share and stop sharing count as modifications for expiry [M]; for engagement audiences, using one as a lookalike seed or creating a lookalike also counts [M]. An expired audience cannot be used for lookalikes [M].
- You can share a lookalike with specified ad accounts in the same Business Center, or with your own TikTok for Business account; only the owner can create a lookalike from a shared audience [M].
- Custom and lookalike audiences can also exclude people from one ad group's target audience to reduce overlap [M].
- Special Ad Category ads cannot use lookalike audiences, nor hashtag-based or premium audiences for exclusion [M].

Common mistakes: location different from the seed, wrong operating-system split, leaving Contain on when you want only new people, and an expired seed [M] and [I].

Sources: F104, F339–F343, F344–F350, F351, F352, F354–F357, F358–F366, F367, F368, F370, F355, F340, F345, F347, F348, F349, F346, F359

### 2.8 Exclusions and retargeting

#### Three terms
**Prospecting** ([**prospecting**](14-glossary.md#prospecting)) means advertising to people who have not yet bought or interacted with you, to find new customers. **Retargeting** ([**retargeting**](14-glossary.md#retargeting)) means advertising to people who already did something (visited your site, added to cart, used your app) to bring them back. An **exclusion** ([**exclusion**](14-glossary.md#exclusion)) is a rule that removes people from the audience an ad group can reach, for example current customers from a prospecting ad group, so you do not pay to show acquisition ads to them [I].

| | Prospecting | Retargeting |
|---|---|---|
| Who is targeted | Broad targeting, interests, lookalikes [M] | Custom audiences built from past actions [M] |
| Needs data connections | Broad targeting leaves options blank, so no audience data is needed to start [M] and [I] | Yes: re-targeting audiences you have already targeted requires data connections to be set up [M] |
| Typical risk | Waste on people who already converted | Audience too small to deliver [I] |
| How exclusions help | Remove customers and recent converters | Remove those who already completed the goal |

#### Where exclusions are set
| Where | What it does |
|---|---|
| Audience Controls (account level) | Excludes Custom or Lookalike audiences on new ads; the account-level audience exclusion pre-fills each new ad [M] |
| Ad group audience settings | Custom and Lookalike Audiences can exclude people from one ad group's target audience to reduce overlap [M] |
| Engagement audience, Exclude People | Enter engagement type, time period and Ad Group ID [M] |
| Website Traffic audience, Exclude People | Removes users matching an event type and time period [M] |
| Audience data | Remove data uploads a file and removes only existing records from a customer-file audience [M] |
| Many ad groups at once | Bulk Import and Export edits settings such as budget, bidding and audience across many ad groups at once (the page's example is 20 ad groups), so exclusions need not be set one ad group at a time [M] |
| Search Ads keywords | Negative keywords can be set at account, campaign or ad group level; up to 10,000 per level (campaign, ad group, ad) and 30,000 in total [M]. Account-level ones are added as broad match by default, one by one under Tools, Search Center, Add Negative Keywords, or bulk-uploaded with the Upload button [M] |

Two features share the word "exclusion" but do not exclude people. **Bulk creative exclusion filters** let you exclude up to 200 videos from paid traffic in an autoselect-video Product GMV Max campaign; they apply to all existing and future videos in the campaign but only to authorized and affiliate posts, not customized posts [M]. Filters combine caption keywords, posting dates and affiliate handles, can be added or removed after publishing through Edit campaign, turn off any Creative Boost using the excluded videos, may worsen performance, and removing them does not restart the Creative Boost or guarantee excluded videos return [M]. Excluded videos can still be seen in organic traffic; fully removing them needs deletion from the TikTok handle or removing the account from the affiliate collaboration [M]. **Category Exclusion** is a brand-safety control edited by a Business Center admin through Brand Safety Hub; changes can apply to all or selected ad accounts, override existing settings for the chosen accounts and do not apply to the Sales objective [M].

#### How to exclude past converters: worked example
The platform's own example: retarget people with add-to-cart events in the past 30 days, but exclude those with purchases in the last 7 days [M]. Arithmetic with invented numbers [I]: 4,000 people added to cart in 30 days; 600 of them purchased in the last 7 days; the retargeting audience becomes 3,400 (4,000 − 600). A custom audience must still have at least 1,000 matched users to be targetable [M]. Note the windows differ on purpose: a long window for the include rule and a shorter window for the exclusion, so recent buyers are removed but older buyers who may need to buy again stay in [I].

#### Retargeting for apps
App retargeting ad groups are supported for Android and iOS 14.5 and lower [M]. They offer custom retargeting audiences, demographics, interests and behaviors, and device [M]; the optimization goals are AEO In-App Event and Value [M]. AEO uses Cost Cap or Maximum Delivery bidding and Value uses Highest Value or minROAS; both are billed as oCPM (optimized cost per thousand impressions) [M]. Placements are TikTok, TikTok Pangle and News Feed App, with Non-Spark or Spark Ads formats [M]. Retargeting campaigns with the Product Sales objective are powered by Catalog [M].

To keep these audiences deliverable, TikTok says avoid narrow targeting by keeping audience size above 30,000 and matched audience above 5,000 [M]. Enabling unattributed events to postback all channel data can broaden the audience and improve delivery [M]. Include phone and email data to raise match rates for iOS 14.5 and above opt-in traffic [M]. Re-engagement uses the in-activity window (default 7 days for Adjust and Branch) [M].

#### Policy
Advertisers may not use audience selection tools to wrongfully exclude specific groups of people from seeing their ads [M]. Excluding "customers" is fine; excluding people by a protected characteristic is not (see 2.10) [I].

#### Common mistakes
- Forgetting that a custom audience needs 24 to 48 hours before it can be used for exclusions [M], so an exclusion audience uploaded the same day may not be ready at launch [I].
- Letting the exclusion audience expire; an expired audience is ignored and delivery runs as if none was applied [M].
- Narrow retargeting that cannot exit the learning phase [M].
- Treating creative exclusion filters as an audience exclusion [M].

Sources: F41, F42, F46, F112, F115, F149, F150, F156, F237, F296, F300, F301, F312, F326–F331, F340, F383–F391, F403, F404, F406, F407, F408, F412–F419, F420–F422, F424, F92, F225, F417, F273, F32, F259, F270, F40

### 2.9 Catalog audiences for prospecting and retargeting

A **catalog** is the product list you upload to the platform: each row is one product with its image, price, stock status and link. A [**catalog ad**](14-glossary.md#catalog-ad) is an ad built automatically from those rows, so you do not make one ad per product by hand. Module 07 covers catalog ads in detail; this section covers only how they decide who sees what. [I]

Two words matter here. [**Prospecting**](14-glossary.md#prospecting) means showing ads to people who have not yet dealt with your business, to find new customers. [**Retargeting**](14-glossary.md#retargeting) means showing ads to people who already did something with your business (viewed a product, added it to a cart), to bring them back. A [**Smart+ Catalog**](14-glossary.md#smart-plus-catalog) campaign is a catalog campaign where the platform chooses the products and creatives shown to each person, rather than you fixing a product for each ad. The help pages describe two forms: one for app prospecting and one for website and app. No page found says that Smart+ Catalog has its own separate audience builder, so the audience decisions are the ones from the earlier sections of this module (automatic targeting, audience controls, exclusions). [M][I]

#### Smart+ Catalog for app prospecting
This form promotes an app to new users using products from your catalog.

| Item | What the help pages say |
|---|---|
| Objective and destination | Sales objective with the App sales destination in Ads Manager [M] |
| Creative format | Single videos, or carousels built from images or videos in your product catalog [M] |
| Carousel | Generated automatically from product detail images, in addition to the videos you choose [M] |
| Product choice | Up to 20 specific products, or the All products option, where the platform dynamically chooses from all available products in the catalog [M] |
| Value goal | Choosing the Value goal spends your full budget in an attempt to maximize purchase value [M] |
| Review | The ads and their catalog products are submitted for review before they can run [M] |

What this drives: the "up to 20" limit versus "All products" is a choice between control and automation. Picking specific products keeps the spend on the items you care about; All products lets the system match products to people on its own. Because your audience is largely automatic here, the product list is the main lever you hold. [I]

Common mistake: assuming a product will run the moment it is in the catalog. Both the ads and the products must pass review first. [M]

#### Smart+ Catalog for website and app
This form drives both website and app actions from one catalog.

1. Make sure the catalog has at least 4 products that are in stock, approved and activated. [M]
2. Have at least one Android or iOS app and a valid website. [M]
3. Connect data: the campaign must include at least one iOS or Android app and one website data connection. [M]
4. Apply the correct settings for your [**mobile measurement partner (MMP)**](14-glossary.md#mmp) for each iOS or Android app before running. An MMP is a third-party service that records what people do in your app after an ad click and reports it back to the platform. [M]
5. Choose products: with the All products option, all products in the catalog are featured. [M]

Data connections are set up through Events Manager, which you open from Tools in Ads Manager; first-time users click Get Started. [M] For measurement, the help pages advise sending at least three events from the upper, middle and lower funnel to the pixel (plus event parameters) for web, and connecting your MMP and passing back all relevant events for apps. [M] Dynamic Showcase Ads require Purchase, View Content and Add to Cart events passed back from the MMP. [M] Without these events the system has little to learn from when it decides whom to retarget with which product. [I]

#### Deeplinks and universal links
A **deeplink** is a link that opens a specific page inside an app (a product page) instead of the app's home screen. To promote products through deeplinks, the catalog must include both iOS and Android URL product attributes. [M] A **universal link** is a link that opens the app if installed and the web page otherwise; it also applies to product clicks that use the page destination in the catalog. [M] If you list only one operating system's URL, people on the other system cannot be sent to the in-app product page. [I]

#### A related creative limit
Smart Performance Campaign creatives cannot be authorized for Top Ads. [M] Only creatives already published in advertising campaigns are shared to Top Ads. [M]

Sources: F430–F441, F458, F461, F477–F480, F493, F499–F501

### 2.10 Special ad category and anti-discrimination limits

Some ads could be used to exclude people unfairly, for example by not showing a job or a loan to a protected group. The platform enforces a **special ad category** policy to prevent discriminatory use of the platform. [M] A special ad category is a label you apply to a campaign that offers housing, employment or credit; these are the "HEC" categories. Special Ad Categories are for advertisers offering housing, employment or credit opportunities to users in the US or Canada. [M]

#### How the limit works
1. When you create or edit a campaign in Ads Manager, you choose a special ad category. [M]
2. The Special Ad Category Toggle then automatically removes restricted targeting options for housing, employment or credit ads. [M]
3. You do not remove them by hand; options you would normally use (for example some demographic or location options) are simply no longer offered. The exact options are listed on a separate help page. [M][I]

The HEC Ad Policy adds to the Anti-Discrimination Ad Policy, which also covers Custom Audiences and other tools. [M] So the limits reach beyond the targeting menu: a customer-file or other custom audience built for a housing, employment or credit ad is also under the policy. [M][I] Advertisers must also follow all applicable local rules and regulations in addition to the platform's ad policies. [M] The platform may add targeting restrictions as it develops new products, when required by applicable laws. [M]

#### Other places where targeting is limited

| Situation | What the help pages say |
|---|---|
| Age-restricted products | Some targeting settings may not be available when advertising to people under 18 [M] |
| Housing, employment, credit (US, Canada) | Restricted targeting options removed when the category toggle is used [M] |
| Zip code or postal code prefix | May not be targetable if invalid, restricted by ad policy, or not yet launched [M] |
| A location that cannot be added | May be unavailable yet, or restricted [M] |
| Canada postcodes | Use only the 3-letter prefix, for example L6V instead of L6V 1B4 [M] |

Common mistakes: choosing no category for a housing, employment or credit ad because the ad "is not really" one, which risks a policy violation; and assuming a location search failure is a bug when the location may be restricted. [I]

For the full policy and what happens on a violation, see module 13.

Sources: F442–F450, F496, F498

### 2.11 Lead generation and audience guidance

This section gathers audience-related tools that matter most for lead generation (collecting contact details through a form) and for catalog and shop campaigns. Practitioner views are in the evidence block below.

#### Audience Insights, exclusions and refresh
- **Audience Insights** is a tool that describes a custom audience (who is in it). It supports these custom audience types: Lead Generation, Engagement, App Activity, Website, Traffic, Challenge, Premium Audience and Business Account. [M]
- **Exclude rules**: in the shop activity audience builder, rules in the Exclude section stop ads from reaching people who took the listed actions. [M] Use this to keep buyers out of a campaign meant for people who have not yet bought. [I]
- **Auto-refresh** keeps an audience current as new people take the action. It is available for engagement, lead generation, challenge, shop activity, app activity, offline activity and website traffic Custom Audiences. [M] No page found says auto-refresh is available for customer-file audiences.
- **Audience enhancement**: custom audiences and audience enhancement are set up in the Tools section of Ads Manager. To enhance an existing audience, click Enhance Audience there. [M]
- **Audience size estimates**: the platform's estimation reports should not be directly compared with third-party reporting. [M]

#### Generate ad card (lead and web campaigns)
The Generate ad card toggle is available for Web campaigns with video and carousel ads in the TikTok feed. [M] Sensitive industries such as Pharmaceutical are excluded. [M] The toggle can be turned off at any time. [M] A generated ad card cannot be previewed or edited in Ads Manager. [M] Because you cannot see it first, review brand and policy fit before leaving it on. [I]

#### GMV Max ROI recommendations
GMV Max is the platform's automated shop campaign type. Its ROI recommendations are optional guidance, not a requirement. [M] More competitive ROI goals generally lead to larger campaign spending and GMV scale. [M] The advertiser makes the final decision based on business situation, margins and GMV goals. [M] This is an audience-size trade-off: a stricter ROI target narrows the people the system will pay to reach. [I]

#### Placements for website conversion
Website conversion ad groups can use TikTok, TikTok Pangle, and Global App Bundle placements. [M]

Sources: F451–F457, F459–F460, F462–F464, F471, F484

## 3. Practitioner evidence

#### Broad versus manual targeting
Practitioner material mostly repeats the platform's own broad-first position and adds a comparison method.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Adcore blog, 2026-07-23 | Cites TikTok best-practice data that campaigns reaching over 80% of potential users in a target country show 15% lower CPA and 20% higher conversion rates on average [P] | Attributed to TikTok best practices; no sample or period given | Matches the platform's own figures (the platform ties them to Q2 2023 testing) [P] |
| Adcore blog, 2026-07-23 | Recommends launching broad, interest and lookalike ad groups at the same time with identical creative to compare them [P] | Author's opinion; no sample or period given | Consistent with the platform's advice to validate each narrowing against broad; the simultaneous layout is the author's own method [P] |

Sources: F84, F180, F206, F226

#### Customer files and overlap
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Adcore blog, 2026-07-23 | Uploaded customer-file audiences typically match at 30% to 70%, depending on list quality [P] | Opinion; no sample or period given | The platform publishes no match rate; it only requires 1,000 matched users. Worked example [I]: a 2,000-row file at 30% gives 600 matches (unusable) and at 70% gives 1,400 (usable) |
| Coinis, undated | Custom audiences need 24 to 48 hours to become available and at least 1,000 matched identifiers before they can be used for exclusions [P] | Opinion; no sample or period given | Agrees with the platform's 24–48 hours and 1,000-match figures for custom audiences generally |
| Coinis, undated | The Audience Overlap report compares up to four audiences at once [P] | Quotes the platform | Agrees with the platform's description |

Sources: F219, F237, F259, F287, F288, F426

#### Lookalike audiences
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Adcore blog, 2026-07-23 | A lookalike needs a source audience of at least 1,000 users [P] | Quotes the platform | Agrees with the platform |
| Adcore blog, 2026-07-23 | Narrow is about 1–3% of the country's population, Balanced 3–5%, Broad 5–10% [P] | Quotes the platform; no source page named | Official pages name the three sizes without percentages. Worked example [I]: in a country of 20 million people, Narrow would be about 200,000–600,000 and Broad about 1,000,000–2,000,000 |
| Coinis, undated | Turn on Omit source so the lookalike does not serve to the seed audience, usually existing customers [P] | Opinion | Same as the official Omit setting |
| Adcore blog, 2026-07-23 | Lookalikes rarely beat interest targeting unless the seed is above about 50,000 users [P] | Opinion; no test data shown | No official page gives a seed size beyond the 1,000 minimum |
| Adcore blog, 2026-07-23 | Move a Narrow lookalike to Balanced only after a sustained week-over-week CTR (click-through rate) decline of 20% or more [P] | Opinion; no test data shown | No official page covers this trigger |

Sources: F356, F357, F359, F371, F372, F373, F374, F375

#### Lead generation (section 2.11)
One trade-press article on lead campaigns reports recommendations from a platform product executive plus the author's own opinions; none comes with test data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| HubSpot article, page updated 2025-06-16, quoting a TikTok Global Head of Product Partnerships (Destainville) | Keep lead forms to a maximum of six questions [P] | Lead gen forms; opinion, no data | No help page found gives a form-length rule |
| Same article, author's recommendation | Set the daily budget at 10 times the expected cost per acquisition (CPA) [P] | Lead gen campaigns; no test data. Example by the reader's arithmetic: expected CPA of 20 USD gives 200 USD per day [I] | Consistent with official guidance that budget should be large enough to learn; a platform page on the lead generation objective recommends a daily budget per ad group of at least 10 times the expected CPA [M] ([source](https://ads.tiktok.com/resources/help/article/lead-generation-objective?lang=en)) |
| Same article | Use dayparting (running ads only on a set schedule) to skip, for example, weekends [P] | Example schedule excludes weekends | Partly supported: scheduling exists, the benefit is not shown |
| Same article | Users are 1.3 times more likely to sign up for something from a TikTok ad than from ads on other platforms [P] | Survey or benchmark; source not named | Not an official figure |

Sources: F466, F467, F527, F528

## 4. Field hypotheses (untested)

#### Targeting breadth, placement and hashtags (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "$0-$1k/Days With TikTok Ads (TikTok Ads Case Study)", date not given | Turning off automatic placements and the News Feed app series limits delivery strictly to the TikTok placement [S] | Duplicate an ad group, change only placement, compare reach and CPA | Official pages say automatic placement widens your audience and Select Placement limits ads to one placement |
| Same video | Competitor hashtags such as #relationship or #couplesworkout can build a 12 to 15 million testing audience pool [S] | Read the size in Audience Size Estimation after adding the hashtags | No official page gives this figure; estimates also count accounts, not people |
| Same video | Targeting users above age 18 with open genders reaches relationship product buyers without excluding converters [S] | Compare against an age 25+ ad group | Official pages describe age and gender as options, not a rule for this product |
| Same video | TikTok recommends interest audience sizes around 14 million, populated automatically from pixel data [S] | Check the size shown for your interest set | No official page found states this size |
| "How To Use TikTok Ads, TikTok Ads Tutorial (Cut Ad Spend in Half)" | Targeting broad by selecting only location and language, instead of adding two more audience filters, avoids halving the reachable audience [S] | Build both versions, compare the size estimates | Consistent with the platform's AND-logic and broad-first statements, not a measured result |
| Same video | Smart Plus lets you toggle automation for targeting, budget and placements separately [S] | Open a Smart+ campaign and check which toggles exist | Official pages say Smart+ selects targeting from what you provide; they do not describe separate toggles |
| "My $164k/m TikTok Ads Strategy (Bid Ladders A-Z)" | A hashtag stack needs at least 30 broad niche hashtags to define the pool [S] | Run a stack of 30 against a smaller stack | No official figure |
| Same video | When running hashtag-targeted ad groups, enable targeting expansion for interests and behaviors [S] | Run the same group with and without expansion | The platform recommends Smart Targeting alongside interests and behaviors |
| Same video | Target ages 18 to 55+ and avoid under-18s, who lack payment capability [S] | Compare the 18–55+ group to the 25+ floor | The platform offers 18 or 25 as the Audience Controls minimum; the payment reasoning is not official |
| "TikTok Spark Ads Tutorial (2026)…" | TikTok recommends broad targeting and relies on its AI to find buyers [S] | Use as the baseline arm | Agrees with the platform |
| Same video | Keep targeting broad but set location and language to match the video's spoken content [S] | Compare against the default language setting | Official pages list language as an option; matching to spoken content is the creator's suggestion |
| "TikTok Ads 5X ROAS Lookalike Audiences Tutorial…" | With a lookalike included, keep gender, age, language and device at no limit [S] | Compare against a demographics-limited copy | Consistent with broad-first; not an official lookalike rule |
| Same video | Configure lookalikes with a balanced size spread and location matching the pixel data origin [S] | Test Narrow, Balanced, Broad side by side | Official pages say to use the same location as the source |
| "How to Create Tik Tok Ads Lookalike Audiences + Testing Strategy" and others | Omit excludes the seed custom audience from lookalike targeting [S] | Check the Omit option in the creation step | Agrees with the platform |
| "How to Create Tik Tok Ads Lookalike Audiences + Testing Strategy" | Test five lookalike variations: broad, balanced, narrow, iOS broad and Android broad [S] | Run five ad groups with the same creative | Official pages support Android/iOS choice and the three sizes, not this set |
| Same video | Restrict lookalike audiences to the TikTok placement and match location to the seed [S] | Compare to automatic placement | Location advice matches official; placement advice is not official |
| "TikTok Ads Tutorial: Build Winning Campaigns with Custom + Lookalike Audiences" | Exclude specific custom audiences from lookalike targeting to avoid overlap or target segments [S] | Add an exclusion and watch the Audience Overlap report | Official pages say custom and lookalike audiences can exclude people from an ad group |
| Same video | Run custom and lookalike audiences in separate campaigns to judge each alone [S] | Split into two campaigns | No official statement |
| "How To Overcome TikTok Ad FATIGUE" | Duplicating winning ad sets pushes delivery into different audience pockets and refreshes the ad ID [S] | Duplicate, keep creative identical, compare delivery overlap | No official statement |

Sources: F85, F86, F87, F88, F89, F90, F91, F181–F186, F205, F376–F380

#### Customer files, windows and retargeting timing (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| "How to Create Tik Tok Ads Lookalike Audiences + Testing Strategy" | A custom audience needs at least 1,000 events per pixel action, such as add to cart or purchase, before it populates [S] | Watch the audience status as events accumulate | Official pages say 1,000 matched users, not 1,000 events |
| Same video | A 30-day lookback gives a large enough data pool [S] | Compare the audience size across windows | The platform lists the windows but gives no recommended one |
| "How to Upload Customer Lists to TikTok Ads" | Customer files are uploaded with contact identifiers such as emails or phone numbers [S] | Follow the file requirements in 2.5 | Agrees with the platform |
| Same video | Customer data files must be pre-hashed CSV or TXT before upload [S] | Upload a raw file and check the match | Differs from the help pages, which accept hashed and original values and hash originals automatically |
| Same video | Wrong column mapping during upload makes the resulting audience match smaller [S] | Upload with deliberately swapped headers | Official pages stress format and header rows for match rate |
| "How to Create Tik Tok Ads Lookalike Audiences + Testing Strategy" | Engagement audiences capture ad clicks, views or watches over 7, 14, 30 or 180 day windows [S] | Check the window list in the engagement step | Official lists differ: 7, 14, 30, 60, 90 or 180 for Video Ads, and 7, 14, 30 for organic and LIVE |
| Same video | Website traffic audiences can track page views, add to cart and completed payments for up to 180 days [S] | Check the maximum in the Include step | The pages reviewed do not state a maximum for website traffic |
| "TikTok Ads 5X ROAS Lookalike Audiences Tutorial…" | Website traffic audiences can use a 60-day window for page views and complete payments [S] | Build a 60-day audience | No official figure for website traffic windows in the pages reviewed |
| "TikTok Ads Tutorial: Build Winning Campaigns with Custom + Lookalike Audiences" | Engagement audiences can be built from likes, comments, shares, saves or downloads over 7, 14 or 30 days [S] | Check the action list | The official list for organic videos names like, share, comment, with no saves or downloads |
| "$0-$1k/Days With TikTok Ads (TikTok Ads Case Study)" | An ad click retargeting audience can cover 180 days with Auto Refresh [S] | Create and check status | 180 days is on the official Video Ads window list |
| Same video | A retargeting audience can be built from people who watched 25% of video ads over 30 days [S] | Build it and check size | 25% views and 30 days are both official options for Video Ads |
| Same video | Launch retargeting about 2 weeks after testing campaigns so audience data builds up [S] | Compare early and late launch audience sizes | No official statement; the 1,000-person minimum is the only hard rule |

Sources: F237, F246, F251, F261, F289–F293, F308, F310, F311, F335–F338, F427–F429

#### Lookalike readiness (section 2.11)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, relayed through an AI notebook summary [S] | Warm up the pixel with at least 100 complete payments, 300 add-to-carts, 3,000 view-contents and 5,000 page views before running lookalikes | Build a lookalike audience at different event counts and compare cost per result | No official page found gives these thresholds |

Sources: F529

## 5. What is not known

- No help page reviewed gives the percentage of the population each lookalike size covers; only a third-party source does.
- The platform's 15% lower CPA and 20% higher conversion figures come from testing it dates to Q2 2023; no sample size, vertical or confidence range is published, and no page found says whether the result still holds as of December 2026.
- Smart Targeting's 5% average CPA improvement is for web conversion advertisers only; no figure was found for other objectives, and no page says how far it expands.
- The pages state the audience expiry rule in two different forms (no qualifying modification versus not applied to an active ad group in 12 months); both are given above, with the page saying all criteria must be met.
- No help page reviewed lists the allowed retention windows for Website Traffic or App Activity audiences, and none describes Lead Generation, Business Account, Challenge or Premium audiences in detail.
- The pages say multiple lookalike audiences cannot be added to multiple ad groups, but do not explain the exact limit.
- The policy update pages do not state, in the lines reviewed, what age counts as the "appropriate audience" for most age-targeted products, nor the market lists for some.
- Step-by-step instructions for zip code upload were not found; only the zip+4 error and the 3,000-selection limit are stated.
- Audience Insights is described as in testing as of December 2026 and not available for all users or markets.
- No page found publishes a typical customer-file match rate or a minimum seed size that makes a lookalike perform well.
- The full list of targeting options removed by the Special Ad Category Toggle is not in the pages used here (a separate help page lists them).
- A platform page states that the source audience for a lookalike audience must have at least 1000 users [M] ([source](https://ads.tiktok.com/resources/help/article/lookalike-audience?lang=en)); no page found gives a minimum size for other audiences, or states how long a catalog product must be live before retargeting works.
- No page found says whether Smart+ Catalog audiences can be narrowed by custom audiences or exclusions.
- No page found confirms the 6-question form limit or the 10-times-CPA daily budget rule.
- Whether the lookalike warm-up numbers from the creator video are real thresholds is unverified.

## 6. Check yourself

1. Why does TikTok recommend broad targeting as the starting point, and what should you do before keeping a narrower setup?
   **Answer:** Broad targeting gives the delivery system the most room to learn and find likely customers, and narrow audiences can make delivery less stable and keep an ad group from exiting the learning phase. Each refinement should be validated against a broad baseline.

2. You pick interests "fitness" and "cooking" and age 25–34. Who qualifies, and why?
   **Answer:** Anyone aged 25–34 who likes fitness or cooking. Selections inside one dimension combine with OR, and selections across dimensions combine with AND, so each extra dimension can only shrink the audience.

3. What does Smart Targeting do, and what will it never expand?
   **Answer:** It starts with your exact targeting and expands it if performance declines, using only the variables you enabled. It never expands age, gender or excluded audiences.

4. How do Audience Controls differ from fully custom targeting?
   **Answer:** Audience Controls are an account-level guardrail layer (location, minimum age of 18 or 25, languages, an exclude audience) on top of automatic targeting, with audience expansion set to NO. Custom targeting hands full control back to you, and TikTok warns it may limit delivery.

5. A customer file has 2,000 emails and a 40% match rate. Can you use the audience? What if the file had 3,000 emails?
   **Answer:** No. 800 matched users is below the 1,000 needed before it can be used in an ad group. With 3,000 emails, 1,200 matched users is enough.

6. What happens if an expired audience is attached to an ad group that goes live later?
   **Answer:** Targeting ignores the expired audience and delivery runs as if no audience had been applied, which can quietly turn a retargeting ad group into a broad one.

7. A person watched your video 20 days ago. Are they in a 14-day window? A 30-day window?
   **Answer:** Not in the 14-day window, but yes in the 30-day window. A retention window counts only actions within that many days.

8. When creating a lookalike from a seed of 5,000 customers, what is the difference between Omit and Contain?
   **Answer:** Omit excludes the seed audience, so ads show only to the lookalike. Contain includes the seed, so ads show to both the lookalike and the seed audience.

9. How would you retarget people who added to cart but leave out recent buyers?
   **Answer:** Include add-to-cart events from a longer window (the platform's example is 30 days) and exclude purchases from a shorter window (7 days), so recent buyers are removed while older buyers who may buy again stay in. The remaining audience still needs at least 1,000 matched users.

10. What changes in targeting when a campaign is placed in a special ad category, and where do you look for the full policy?
    **Answer:** Restricted targeting options are removed automatically, including automatic targeting and lookalike audiences, and in the US and Canada age, gender, zip code and marital or parental status targeting are not allowed. The full policy and what happens on a violation are in module 13.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): the learning phase and delivery logic explain why broad audiences and sufficiently large audiences perform more steadily.
- [03 — Campaign structure](03-campaign-structure.md): targeting is set at the ad group level, and Smart+ campaigns use automatic targeting by default.
- [06 — Creative](06-creative.md): the system picks which ad to show to whom, so several fresh ads per ad group matter alongside audience choices.
- [07 — Catalog and commerce](07-catalog-commerce.md): catalog ads decide who sees which product using the audience and exclusion choices from this module.
- [10 — Measurement](10-measurement.md): attribution windows and event data determine which actions can build website and app audiences.
- [13 — Policy and privacy](13-policy-privacy.md): special ad category rules, age-targeting requirements and anti-discrimination limits are covered in full there.
