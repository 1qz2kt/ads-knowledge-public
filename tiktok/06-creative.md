# 06 — Creative

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (consistency sweep part 2: split-test level scoped to its setup flow); earlier: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-17 (catch-all blocks folded into their topics, no statement changed; see section 8)

**Where this sits:** This module covers the part of an ad people actually see. It comes after the setup modules (how delivery works, how campaigns are built) and feeds the commerce, awareness and creator modules that depend on good ads.
**Read first:** [01 — How delivery works](01-system-model.md) and [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Check a video or image against the limits the platform enforces, and know which limits the help pages do not state.
- Set up Spark Ads from an existing post, including the authorization steps and the common errors.
- Use Symphony tools, understand credits, and apply the AI-content labelling rules.
- Spot signs of creative fatigue and plan a refresh.
- Design a split test that can actually produce a trustworthy winner.

## 1. The idea in plain words

Imagine you run a small shop and you hire someone to stand outside and call people in. You can choose the street, the hour and how much you pay them. But once a passer-by looks up, only one thing matters: what the caller says and shows in the first moment. In advertising, that moment is the creative: the video or image, the words, and the button.

Everything else you set up in Ads Manager, such as audience, budget and bid, happens out of sight. The viewer never sees it. They see the ad, and they either stop or keep scrolling. That is why a beginner should care: you can set up a campaign perfectly and still get little, because the ad itself did not earn a second of attention.

This module follows the life of an ad. First you make sure the file is accepted at all, because the platform has technical limits on shape, size, length and text. Then you choose where the ad comes from. You can build it fresh, or you can promote a post that already exists on TikTok, which needs the post's owner to give permission. You can also ask the platform's AI tools to help draft video, text and variations, and when AI is involved there are labelling rules to follow.

Then the ad goes live, and a quiet problem appears. The same people see it again and again, and each showing earns less. The ad is worn out, and you need fresh versions.

Finally, how do you know whether a new version is really better? Not by a hunch or a lucky week. You run a fair contest: two versions, one difference, a clear measure picked in advance, and enough time and money. Done properly, the test either names a winner or tells you honestly that it cannot tell. Learning to accept that second answer is half the skill.

### Key terms used in this module

- [**creative**](14-glossary.md#creative): the part of an ad a viewer sees and hears, meaning the video or image, the text lines and the button. Audience, budget and bid are setup the viewer never sees. [I]
- [**specification**](14-glossary.md#specification): the technical limits a file or text field must meet before the platform accepts it, such as shape, pixel size, file size, length and character counts. [I]
- [**aspect ratio**](14-glossary.md#aspect-ratio): the width of the picture compared with its height. 9:16 is a tall phone screen held upright, 16:9 is wide, 1:1 is square. [I]
- [**Spark Ads**](14-glossary.md#spark-ads): ads that promote an existing organic TikTok post, your own or a creator's who has given permission, instead of a video made inside Ads Manager. [I]
- [**authorization code**](14-glossary.md#authorization-code): a code (also called a video code or post code) that a post's creator generates to let an advertiser use that post as an ad. [I]
- [**Symphony**](14-glossary.md#symphony): TikTok's set of AI tools for making ad creative; Symphony Creative Studio is the workspace. [M]
- [**credit**](14-glossary.md#credit): Symphony's unit of usage for video generation, at one credit per second of generated video. [M]
- [**AIGC**](14-glossary.md#aigc): AI-generated content, meaning images, video or audio made or changed by AI. [I]
- [**disclaimer**](14-glossary.md#disclaimer): an on-ad notice, such as the AI-generated content label or legal and compliance text. [I]
- [**interactive add-on**](14-glossary.md#interactive-add-on): an extra clickable or animated element layered on a video ad, beyond the video and button. [I]
- [**hook**](14-glossary.md#hook): the opening moment of a video, meant to stop the viewer from scrolling away. No platform page defines it or sets a required length. [I]
- [**creative fatigue**](14-glossary.md#creative-fatigue): the decline in an ad's results after the same people have seen it many times, so each further showing earns less. [I]
- [**split test**](14-glossary.md#split-test): running versions against each other on separate, non-overlapping audiences with one thing different, so a difference in results can be pinned on that one thing. [I] TikTok's pages describe two setup flows that test at different levels: the Ads Manager toggle compares two ad groups (the platform designs it as an A/B test with a 90% confidence rate), and Experiment Manager (Alpha) and the Custom option compare two campaigns. [M]

## 2. Mechanics

### 2.1 Why the ad decides who sees it

#### What a creative is

A [**creative**](14-glossary.md#creative) is the part of an ad that a viewer actually sees and hears: the video or image, the text lines, and the button. Everything else in an ad (audience, budget, bid) is setup that the viewer never sees. [I]

The platform's help pages found for this module do not contain a plain-language explanation of how the creative changes which people see the ad or what it costs. What the pages do say is narrower, and it is worth knowing exactly what it is.

#### What the platform says about creative and delivery

- In Search campaigns (ads that appear when someone searches inside TikTok), every creative and every keyword inside an ad group has its own score. The scores are not averaged across the group. [M] The practical meaning is that one weak creative does not drag a strong one down inside the scoring, and one strong keyword does not rescue a weak creative. [I]
- An ad group (a bundle of ads that share budget, audience and schedule) holds several creatives, and each creative is one video or one carousel image ad. [M]
- Search campaigns use the same video and image formats as in-feed campaigns (ads placed between videos in the main scrolling feed), so an in-feed creative can be reused. [M]
- Search ad groups work best when the keywords inside one group belong to a single product or service. [M]
- In Search, the extra titles you enter are used only in Search delivery, and different viewers may see different titles. [M]
- The landing page (the web page the ad sends people to) should match the visual and text promises the creative made. [M]
- In travel ads, basic ad text is covered by the travel cards that slide over the video, so the brand name should be shown inside the video itself. [M]
- Symphony Creative Studio, TikTok's AI creative tool covered in 2.5, has no direct connection with the TikTok recommendation algorithm. [M] So using an AI tool does not by itself change how the ad is delivered. [I]

Sources: F19, F20, F21, F22, F23, F24, F27, F202

#### Where to look at other ads: Creative Center and related tools

**Creative Center** is a free TikTok site that shows example ads and trends. It can be used without logging in, but logging in is recommended to reach all features. [M]

Whether your own ads appear in its Top Ads list is under your control. Ads appear in Creative Center Top Ads only if you tick Asset Authorization at the ad level or approve the Creative Center pop-up; leave it unticked to keep them out. Separately, a private video becomes public once it is used in a campaign. [M] Common mistake: believing the private status of a post hides it after it is used in a campaign; it does not.

The TikTok for Business MCP Server (MCP is a standard way for an AI assistant to call another service) lets an agent find top-performing organic videos for paid campaigns. [M] The Social MCP Server lets AI agents pull trending keywords, hashtags, Commercial Music Library tracks, brand mentions, post insights and account benchmarks. [M]

Sources: F28, F86, F112, F359

#### The hook

A [**hook**](14-glossary.md#hook) is the opening moment of a video meant to stop the viewer from scrolling away. [I] No platform page found defines the term or gives a required length; creator claims about hook timing are listed in the claims-to-test tables at the end of this part.

Sources: none (definition is explanation)

### 2.2 Video and image specifications

#### What a specification is

A [**specification**](14-glossary.md#specification) (spec) is the set of technical limits a file or text field must meet before the platform accepts it: shape, pixel size, file size, length, character counts. [I] The platform's help pages say only that ad specifications must meet TikTok platform requirements, and that creating ads also needs the account to hold the right permissions and content that meets TikTok's requirements. [M]

An [**aspect ratio**](14-glossary.md#aspect-ratio) is the width of the picture compared with its height. 9:16 means 9 units wide for every 16 tall, which is a tall phone screen held upright; 16:9 is a wide screen; 1:1 is a square. [I] Example: a 1080 by 1920 pixel video has a ratio of 1080:1920, which reduces to 9:16. [I]

#### How much the pages found actually specify

The help pages collected for this module give full numbers for one format family only (Global App Bundle image ads) plus scattered limits for other features. They do not give a general table of video ratio, length, file size and file type for in-feed video ads. Those are listed under "What is not known" below. Treat any other spec you read elsewhere as unverified until you check the format's own page in Ads Manager.

#### Global App Bundle image ads

Global App Bundle ads are app-install image ads. Their image and text limits are:

| Item | Limit |
|---|---|
| Vertical image | 9:16, at least 720 by 1280 pixels [M] |
| Horizontal image | 16:9, at least 1280 by 720 pixels [M] |
| Square image | 1:1, at least 640 by 640 pixels [M] |
| Image file size | within 100 MB [M] |
| App name | 4 to 40 Latin letters, or 2 to 20 Asian characters [M] |
| Brand name | 2 to 20 Latin letters, or 1 to 10 Asian characters [M] |
| Ad description | 1 to 100 Latin characters, or 1 to 50 Asian characters [M] |
| Emojis | not allowed in app or brand names [M] |
| Description characters | no emojis, and no { } or # characters [M] |

Worked example: a vertical image of 1080 by 1920 pixels meets the vertical minimum, because 1080 is at least 720 and 1920 is at least 1280. [I] A vertical image of 600 by 1067 pixels is 9:16 in shape but fails the minimum. [I]

#### Carousel and catalog formats

- A carousel ad shows several swipeable images. Carousel images should carry about 10 words of text or fewer, and text should sit on a high-contrast background so it stays readable. [M]
- Catalog Carousel adds black bars or a border around smaller images. [M] So an image smaller than the card is not stretched; it is padded. [I]
- Catalog Video takes both video and travel card content from the product catalog (a structured product list), one video per product. [M]
- With Dynamic formats on, the campaign assembles and delivers Catalog Video, Single Video and Carousel formats automatically, according to the optimization goal. [M]
- Multi-link Carousel Card takes images from the catalog and maps each image to its own URL. [M]

#### Text and button rules that act like specifications

- Ad text captions on non-Spark ads show in one fixed white font; custom font, size and formatting are not supported. [M]
- The call-to-action (CTA) button is the clickable button such as "Shop Now". Its end-of-video colour depends on the buying method used to purchase the ad. [M] The landing page type that affects where the CTA is placed is either App Download or Landing Page. [M] CTA placement in Spark Ads is covered in 2.3.
- An ad group allows a maximum of 50 ads; delete unused ads to add more. [M]
- If Ads Manager behaves oddly while building ads, the help page tells you to clear its cache by opening a reset_cache address with your Ads Manager ID in place of XXX. [M]

Common mistakes: designing at the wrong shape and relying on automatic padding; putting text in the lower left of a travel ad where cards slide over it (see 2.8); using emojis in Global App Bundle names.

#### Regional differences

Several features are limited by region or account: BytePlus tokens are unavailable in the United States or Canada, translate and dub is unavailable in Texas and Illinois, and Prime Time and Identity are available only to some markets or accounts (all covered in later sections). No page found gives country-by-country ratio or size differences for ad files.

Sources: F9, F26, F38, F52–F66, F75, F155, F169, F266, F328, F340, F352, F378

### 2.3 Spark Ads

#### What Spark Ads are

A normal ad is made inside Ads Manager and shows under an identity the advertiser sets up. A [**Spark Ad**](14-glossary.md#spark-ads) instead promotes an existing organic TikTok post (a post published normally, not as an ad), either your own or a creator's who has given permission. [I] The help pages say linked accounts let you use native posts from your TikTok account to publish Spark Ads. [M] Spark Ads can be made only when the Identity feature is turned on, and a TikTok account must be selected as the identity for every Spark Ad. [M] Identity setup is in 2.4.

Spark Ads and non-Spark ads can be combined in the same ad group. [M] Each TikTok Ads Manager account supports a maximum of 10,000 Spark Ads. [M] Story videos and Duet carousels cannot be used (errors below). [M]

#### Authorization codes

An [**authorization code**](14-glossary.md#authorization-code) (also called a video code or post code) is a code the post's creator generates to let an advertiser use that post as an ad. [I] Key facts:

1. The creator chooses the authorization duration in the post's ad settings: 7, 30, 60 or 365 days. 180 days is not an option. [M] Authorization requests sent through Content Suite (a tool inside TikTok One for creating and launching Spark Ads) default to 365 days. [M] The pages found do not state how long the code itself is.
2. Up to 20 video codes can be authorized in one batch. [M]
3. Duets and Stitched posts with two creators need codes from both creators. [M]
4. A video code can be deleted only after every ad using that video is deleted. [M]
5. Exporting selected authorized videos from Content Suite emails a CSV file (a plain comma-separated spreadsheet file) that includes each video's code. [M]
6. If there are no authorized posts yet, click Authorize and complete the Apply for Authorization pop-up. [M] Authorized-account Spark Ads need an account or video authorization application in Business Center (TikTok's account-management hub). [M]

Worked example: a creator authorizes a post for 30 days starting 1 March. An ad on that post scheduled to run until 15 April triggers the "authorization ends before the ad's end time" error, because 30 days from 1 March ends about 31 March. The creator must extend or reissue the authorization. [I]

#### Branded Buzz videos

Eligible Branded Buzz videos have a 180-day Spark window that starts when the video is approved for Branded Buzz eligibility. They can be used for Spark Ads only after they appear in the TikTok One campaign experience. [M] Select Sync in TikTok One to send an eligible video to Ads Manager; use the Source filter and pick Branded Buzz to find synced videos in the TikTok posts tab. [M] Auto-sync is off by default for videos authorized in Content Suite within TikTok One. [M] The 180-day Branded Buzz window is a different thing from the 7/30/60/365-day authorization choice above. [I]

#### Push and pull methods, and visibility

Two routes bring a post into an ad: you pull an existing post using an authorization or linked account, or you push a video made in a tool so that it is published under your account. [I]

- Push Spark Ads require connecting a TikTok account after the creative selection is confirmed. [M] In the Ad tab, turn on Use TikTok account to deliver Spark Ads before connecting. [M] From the Creative Selection Drawer, after selecting the post and clicking Link TikTok Account, submitting the ad publishes Spark Ads with the linked account. [M]
- A pushed Spark Ad video is published under the linked business account in private mode after ad review. [M]
- A video's privacy status cannot change during promotion, though the TikTok Ads Only Mode can be turned on. A Spark Ad post must be public (error not_public_video). [M]
- Authorized Posts must be allowed in the creator's profile in the TikTok app before a Spark Ad can use the post. [M]

**Show through ads only** mode keeps a post off the profile so it appears only as an ad:

- The toggle appears only for push-method Spark Ads, not for pulled posts or video-code videos. [M]
- It is off by default for new posts made in the TikTok app, and on by default for new ads created in TikTok Ads Manager. [M]
- Posts with it on get no organic views and therefore no organic engagement metrics, and campaigns cannot use paid and organic optimization for them. [M]
- Posts set this way no longer appear under the TikTok posts tab in Creative Library. [M]

Where engagement goes: for boosted posts, views, comments, shares, likes and follows gained during the boost are credited to the organic post; the exception is Show through ads only mode, where there are no organic views. [M]

#### Where the CTA button appears

In non-Spark ads, the call-to-action (CTA) button appears at the bottom of the in-feed ad while it plays, in the comment panel, and at the end of the video. [M] In Spark Ads it appears in those places and also on the Profile Page of the publishing Identity, where its text changes depending on whether it leads to an App Download Page or a Landing Page. [M]

#### Common errors and fixes

| Error | Meaning | Fix |
|---|---|---|
| 4002 video_unavailable | Video breaks community guidelines [M] | Contact the creator or pick another post |
| 4002 video_deleted | Video was deleted [M] | Cannot be used for ads; pick another |
| auth_code_not_found | Post code was deleted [M] | Creator generates a new one |
| 4013 auth_code_format_error | Post code is incorrect [M] | Verify or regenerate |
| auth_code_error | Post code is incorrect [M] | Choose a different post or make sure the codes match |
| 4025 auth_code_expired | Authorization expired [M] | Creator extends it |
| 900010 | Authorization ends before the ad's end time [M] | Creator adjusts it |
| -500 call_rpc_fail or call_db_fail | Code processing error [M] | Refresh or retry later |
| 930002 mention_multiple_videos | Post tags multiple posts [M] | Choose a post that does not |
| 900012 illegal_item_status_error | Post breaks a community rule [M] | Cannot be used |
| 4027 story_video_not_supported | Story videos cannot be Spark Ads [M] | Use a normal post |
| 4042 carousel_duet_not_supported | Duet carousels cannot be Spark Ads [M] | Use another post |
| 900003 | Post with a duet or multiple involved people is blocked [M] | Choose another post |
| not_public_video | Post is not public [M] | Make it public |
| 900011 anchors_status_error | Post's anchor status does not support Spark Ads [M] | Choose another post |
| user_permission_missing | Your account lacks permission to create ads [M] | Contact your account manager |

Sources: F29, F31, F36, F67, F76, F95–F110, F113–F118, F120, F121, F124–F129, F138, F140, F141, F142, F144–F147, F221, F222, F228, F229, F230, F338, F360, F377

#### Spark Ads: caption is locked
A post that is authorized as an ad through [**Spark Ads**](14-glossary.md#spark-ads) (ads that run from an existing organic TikTok post) can no longer have its caption edited after authorization [M]. The mechanism is that the ad points at the live post, so the caption you approved is the caption people see; any wording change must be made before you authorize [I].

Sources: F433

### 2.4 Account sharing and partner access

#### Identity: who the ad appears to come from

The **Identity** setting decides which TikTok profile an ad appears under. [I] Rules:

- With Identity enabled, Spark Ads can use only posts from your linked TikTok account or posts another creator has authorized. [M]
- With Identity disabled, ads publish with Custom Identity, which is the only way to publish non-Spark ads. [M]
- In setup, check Use Account Owned by You or Use Other Authorized Account or Post. [M] The second type lets you make Spark Ads only from posts whose creators have authorized you. [M]
- For the owned-account type, the TikTok account must be linked to a TikTok for Business account and upgraded to a TikTok Business Account. [M] If no account is linked, click Link Account; if the linked account is not a Business Account, click Upgrade to Business Account. [M]
- Select a TikTok account linked to your TikTok for Business account, or one that has given permission to use its videos. [M]
- Each TikTok account's posts can be used in at most 2,000 ads, counted across both identity types. [M]
- If the Identity setting is not visible in Ads Manager, it is not available to that account at this time. [M]

#### Linking a TikTok account to a TikTok for Business account

Linking lets one login serve both products. The help pages describe three ways to link. [M] One of them: on the TikTok for Business log-in page, click Log in with TikTok, click Authorize, then choose Link with an existing TikTok For Business account. [M] The TikTok for Business account must be authorized to access your TikTok account before linking succeeds. [M]

After linking, you can use your TikTok or your TikTok for Business credentials to enter Ads Manager and Business Center, and the linked account's name shows in the TikTok Account field on the User Settings page. [M]

Constraints and fixes:

- Only one TikTok account can be linked to one TikTok for Business account at a time. [M]
- If linking fails because the TikTok account is already linked elsewhere, log out and try a different TikTok account. [M]
- If you have no TikTok account while connecting on the ad creation page, complete the required information, check the authorization boxes and choose a business category. [M]

#### Sharing a TikTok account with partners

A partner here means another business (an agency, for example) that needs to publish or promote posts on your TikTok account without logging in as you. [I]

Requirements: only a Business Center member with Admin access can share a TikTok account. The account must be linked for account management or created within Business Center first, and an account linked for account management can be shared only after the account user grants sharing permission. [M] If the Partners tab is missing, the account user has likely not granted that permission. [M] Partners can receive only the permissions the Business Center already holds. [M]

Steps:
1. Open the TikTok account in Business Center and go to the Partners tab. [M]
2. Click Share with partner. [M]
3. Choose permissions. To let partners run Spark Ads, turn on Existing posts and Publish and manage new videos. [M]
4. Choose the visibility: Show through ads only is recommended so partner posts do not appear on your profile; Show on TikTok profile and in ads lets partners publish posts that do appear. [M] With Show through ads only, partners cannot turn the toggle off when creating Spark Ads. [M]
5. After sharing is confirmed, the account owner gets an automatic notification in the TikTok mobile app. [M]

Common mistake: sharing before the account user has granted permission, then looking for a Partners tab that does not exist yet.

#### Managing comments on ads

- To manage ad comments, your account must be linked to a TikTok account. In Ads Manager, open Comments or Comments Manager from the Tools menu. [M]
- Replying to comments on a Spark Ad needs authorization to use the business identity that created the ad. For Spark Ads made with Use account owned by you, only the user linked to that TikTok account can reply. For Spark Ads made with an authorized account or post, only a user with access to that account or post can reply. [M] A reply appears as the business entity that created the ad. [M]
- To act on many comments, tick the check box beside each. Bulk comment export supports only the XLS format. [M]
- Users must be blocked from the TikTok Ads account using their TikTok ID. Blocked users can also be managed in the Block Users section under Assets. [M]

Sources: F38, F39, F41, F82, F122, F123, F132–F137, F156–F168, F170–F179, F289, F310, F311, F339, F380, F406, F407

#### Managing comments on ads: actions in Ads Manager
Ads that run with comments switched on collect public comments, and Ads Manager (the TikTok tool where ads are built and run) has a comment screen for handling them. These are the actions the help pages describe.

| Action | What happens | Reverse it |
|---|---|---|
| View Details | Lets you watch the ad, see its details and its ad group ID, and read the comments and replies [M] | Not applicable |
| Like a comment | Select the comment and click Like. It then shows a solid heart icon, a Liked status and a "Liked by creator" label [M] | Not stated in the pages found |
| Block a user | Hides all of that user's new and existing comments on your ads. The blocked user can still comment, but only that user sees the comment [M] | Click Unblock User; their comments become visible again [M] |
| Blocked word | A comment that contains a blocked word cannot be hidden or unhidden by hand [M] | Not stated in the pages found |
| Bulk export | Includes all supported comment dimensions (the columns the tool can report) [M] | Not applicable |

Why the block behaves this way: the blocked person is not told. They still see their own comment, so they have no signal to retaliate or retry, while everyone else sees nothing [I]. A common mistake is to try to hide a comment that was caught by a blocked word. The tool does not allow it, because the word filter already decides its visibility [M].

Sources: F424–F431

### 2.5 Symphony Creative Studio and Symphony Agent

#### What Symphony is

[**Symphony**](14-glossary.md#symphony) is TikTok's set of AI tools for making ad creative. Symphony Creative Studio is the workspace; it is accessed on desktop with a TikTok for Business account. [M] First-time users complete their profile and accept the Creative GenAI Terms. [M] It is free to use for all advertisers, though some generation uses credits (below). [M]

Data and ownership: Symphony Creative Studio currently does not send inputs or outputs to TikTok or use them to train other AI models. [M] Outputs made with Symphony generative-AI tools belong to the user unless otherwise stated. [M] It shows a new showcase of AI-generated TikTok samples every 24 hours. [M] Generated content is moderated and policy-reviewed before it is cleared for publishing on TikTok. [M] Safety filters apply to generated content, and wrongly flagged content can be disputed with a TikTok representative. [M]

The tools covered by the pages found: video generation, image generation, avatar videos, translate and dub (2.6), video editing, and Symphony Agent.

#### Account Center and linking ad accounts

Open Account Center by clicking the credits or tokens icon at the top right of Symphony Creative Studio. [M] Account Center is available to TikTok advertisers globally. [M] It links advertiser (Ads Manager) accounts to Symphony, because credits plan level, credits, queue priority and some advanced features depend on linked ad account spend. [M] With several linked accounts, the one with the highest spend sets the credits plan. [M] When linking a client's advertiser account, the client's administrator must approve the request before it takes effect. [M] Some links need approval before they become active, and a link request that shows Expired was not completed in time and usually must be resubmitted. [M]

BytePlus tokens are an alternative to credits for some generation (see 2.6). You must connect a BytePlus account, existing or new, before using BytePlus tokens. [M] BytePlus account and token features are not available in the United States or Canada. [M]

#### Credits

A [**credit**](14-glossary.md#credit) is Symphony's unit of usage for video generation. [M]

| Rule | Detail |
|---|---|
| Cost | Video generation uses one credit per second of generated video length [M] |
| Free of credits | Image generation, avatar videos, translate and dub, and video editing do not use credits [M] |
| Price shown first | Symphony displays the credit cost before you start a generation [M] |
| Refresh | Balances refresh every Monday at 12:00 AM UTC; unused weekly credits do not roll over [M] |
| Out of credits | Video generation that needs credits is blocked until the balance refreshes [M] |
| Bonus credits | Follow a weekly cycle and expire when their active grant window ends [M] |
| More credits | From a higher Symphony plan, or bonus credits when eligible spend conditions are met [M] |
| System failure | Credits are refunded automatically when a generation fails because of a system error [M] |
| Plan timing | Linking an Ads Manager account makes the plan status take effect immediately; a plan status triggered by ad delivery takes effect the next Monday at 12AM UTC [M] |
| After Sora ended | Remaining credits stay valid and can be used on all other models [M] |

Worked example: a 10-second generated video costs 10 credits. [M] If your weekly balance were 100 credits (an illustrative number, not a real plan size), you could make ten such videos, or six 15-second videos (90 credits) with 10 credits left over, and the 10 leftover credits would expire on Monday. [I]

If Symphony-made video spend is not counted, submit the Ads Manager video ID through Upload Video for Tracking. If automatic matching fails, submit the Symphony-generated asset for review. [M]

#### Writing video prompts

A prompt is the written instruction you give the generator. The help page's guidance:
- Simple, descriptive prompts give more accurate results than complex ones. [M]
- Keep a prompt to a single scene without transitions; generate several scenes separately and join them in a video editor. [M]
- Avoid back-and-forth or system-style prompts; state directly what to show. [M]
- Avoid split-screen layouts in prompts. [M]
- A text-to-video prompt can be extracted from a reference image or video that is under 10 seconds; the reference's visuals are not used in the final video. [M]
- If a generation fails, regenerate with the same prompt before rewriting it. Generation typically takes a few minutes. [M]
- Image generation accepts up to 4 reference images, and images from different generations can be combined to send to Ads Manager or use in Remix videos. [M]

#### Symphony Agent

Symphony Agent is a chat-style assistant that plans and produces a video. It can generate a 15-second video in about 5 minutes. [M] It can start from a top ad trend, a TikTok template, your own reference video or a free-text prompt. [M] It does not copy existing ads; it analyzes hooks, storytelling and calls to action to make original content. [M] Non-compliant images or text are blocked before generation, and human faces in product images are flagged automatically for review. [M] Agent access depends on the ad spend of the Ads Manager account linked to Symphony Creative Studio; after the Sora deprecation, this is the rule. [M]

Auto Mode and Manual Mode:

| | Auto Mode | Manual Mode |
|---|---|---|
| Steps | Skips step-by-step confirmations; goes from input to finished videos [M] | Confirmations at each step [M] |
| Time | The page says about 5–6 minutes; its comparison table says about 5–10 minutes [M] | 15+ minutes [M] |
| Output | Up to 3 videos per session [M] | One video at a time [M] |

The two timing figures for Auto Mode come from different places on the same help page and differ; plan on the wider range. [I] You cannot switch modes inside an active chat; flip the toggle from Manual to Auto before starting a new chat. [M] Setting the number of videos to 2 or 3 makes the agent produce variations in parallel; with a detailed storyboard, the variations share that storyboard with different visual seeds, and with only a product description the agent matches the product to several creative strategies. [M] A target language must be chosen when voiceover is set to AI-recommended or Yes. [M]

AI Edit: sending an AI Edit prompt regenerates only the selected scene, not the whole video; click Save after all edits to render the final video. [M] The Fix the product method accepts up to 3 reference images of your real product. [M]

Exporting: Export from the agent page downloads the video or syncs it to Ads Manager. [M] Individual clips from video generation can be sent with Sync to Ads Manager. [M] Exporting needs you to select the account linked to your profile or search for an Ads Manager account ID. [M]

Sources: F25, F30, F68, F69, F77, F78, F81, F91, F92, F111, F119, F131, F154, F155, F181–F183, F192–F215, F218–F220, F223–F226, F231–F240, F269, F288, F290, F362, F372, F373, F374, F375, F376, F34, F35

#### Symphony Creative Studio: content limits and tips
[**Symphony**](14-glossary.md#symphony) is TikTok's set of AI creative tools. The help pages give these limits and behaviours.

- Prompts that name or show public figures or celebrities are rejected [M].
- Product avatars (AI presenters that show your product) do not support clothing accessories such as shoes, hats, sunglasses or bracelets [M].
- Someone who believes their likeness or rights were used inappropriately can submit a request through TikTok's privacy webform [M].
- In Symphony Agent (the assistant that edits and assembles videos), a custom prompt for AI Edit can include up to three reference images so the AI can match a specific appearance [M]. After an AI Edit, the pages advise waiting around 3 to 4 minutes before comparing the new scenes with the original [M].
- In Auto Mode, the music and voiceover preferences each accept three answers: AI-recommended, Yes or No [M].

Sources: F418–F423

### 2.6 Dreamina Seedance access and AI video limits

#### Dreamina Seedance: what it is and who gets access

Dreamina Seedance is an AI video generation model offered inside Symphony. Videos are created on desktop, are 4 to 15 seconds long depending on generation mode, and can be exported to Ads Manager or downloaded as MP4 or JPEG. [M]

Access runs on either Symphony credits or BytePlus tokens; if both are available you choose which to use. [M] BytePlus token access depends on account setup, region and currently supported models. [M] If credits run out or the daily limit is hit, BytePlus tokens can be used if available. [M]

Spend rules:
- To use credits, the Symphony account must be linked to an advertiser ID that spent at least $5,000 USD in 30 days. [M]
- Access unlocks automatically when the linked advertiser ID spent at least $5,000 USD in the preceding 30 days; meeting the requirement grants access at the next weekly refresh, with no separate request. [M]
- Symphony checks every Monday using the most recent 30-day spend. [M] With several linked advertiser IDs, the one with the highest 30-day spend determines access. [M]
- Access can be lost at the next weekly refresh if 30-day spend falls below $5,000 USD. [M]
- Direct advertisers get access automatically after $5,000 USD or more in 30 days; advertising agencies must contact a TikTok representative to request access. [M]
- Buying BytePlus tokens grants access regardless of spend-based credit qualification. [M]

Worked example: an advertiser spent $4,200 in the 30 days before Monday, so no credit-based access that week. The next Monday the 30-day total is $5,350, which is at least $5,000, so access appears at that refresh. If the total later falls to $4,900, access can be lost at the following refresh. [I]

Appeals: if you believe you were wrongly excluded, hover over the Dreamina Seedance option in the model dropdown and use the pop-up link. The appeal must include your Symphony user ID, found under the profile icon at top right. Appeals are typically reviewed within 3 to 5 business days. [M]

Model variants: Standard is the default, with premium fidelity and stability and the broadest features (Agent, Image to Video, Text to Video, Avatar). [M] Fast and Mini variants currently support Agent and Reference to Video. [M] Which variants you can use depends on your subscription tier and access tier. [M] Choose the model from the model dropdown after selecting video generation. [M]

Limit during the first rollout of Seedance 2.0: images or videos with real faces cannot be used as references. [M] Videos made earlier with Sora 2 stay in the Library for viewing and download. [M]

#### Labelling AI content: AIGC and disclaimers

[**AIGC**](14-glossary.md#aigc) means AI-generated content: images, video or audio made or changed by AI. [I] Every video exported from Symphony Creative Studio, including from the video editor, carries an AI-generated label, per TikTok ad policy. [M]

A [**disclaimer**](14-glossary.md#disclaimer) is an on-ad notice. Facts:
- The ad disclaimer toggle puts the label at the bottom of the in-feed ad instead of inside the creative, and it shows for the whole ad. [M] It works with both Spark Ads and non-Spark Ads. [M]
- A disclaimer is mandatory for AI-generated, synthetic or manipulated media, whether images, video or audio; the About ad disclaimers page (last updated September 2025, re-read 2026-12-18) covers images, video or audio that are completely AI-generated and real material significantly modified by AI (F437). The AI-generated content disclaimer adds a text label saying the ad includes such content. [M] The Add disclaimers page (read 2026-12-05) narrows this: the disclaimer applies to an ad when all of the page's listed conditions are met, including being a TikTok ad, and Spark Ads are not covered by the toggle and must disclose AI content under the Community Guidelines instead. [M] The ad policy page says significantly edited or AI-generated content must carry the AIGC label or your own clear disclaimer, caption, watermark or sticker. [M] The pages differ in how broad the duty is, so when unsure label any AI content you supply. [I]
- TikTok suggests disclaimers for branded drug ads (prescription and safety information) and automobile financing ads (financing terms and rules). [M]
- A standard disclaimer is text-only, maximum 90 characters. A clickable disclaimer allows at most three links to externally hosted pages, and currently the only data available for it is the Pixel on the web page to track events (the Pixel is TikTok's tracking code placed on a website). [M]
- The feature may not appear if it is not available to your account. [M]

Common mistake: assuming the Symphony label replaces the need to check disclaimer rules for your industry. The pages found do not say it does. [I]

#### Translate and dub

Translate and dub converts a video's speech into other languages. It is unavailable to users in Texas and Illinois. [M]
- Under Voice, choose Clone to reuse the original speaker's voice, or pick a stock voice. [M]
- Replace existing subtitles places translated subtitles over the original subtitles. [M]
- Lip-sync matches on-screen speech to the dubbed languages and is rendered when the video is exported. [M] It fails with multiple speakers, covered lips or mouth, poor lighting, or background noise. [M]
- Only minor script edits such as fixing typos are permitted on the generated translation script; changes that materially alter the substance, message or tone, or misrepresent the people shown, are not permitted. [M]

Sources: F7, F51, F70–F74, F184–F191, F227, F241–F267, F270–F274, F356, F357, F434, F435, F436, F437

#### Disclaimers: link title limit
A **disclaimer** ([**disclaimer**](14-glossary.md#disclaimer)) is a short legal or compliance note shown with an ad. When it is clickable, it has three link titles, and the three titles together may use at most 40 characters [M]. Worked example: titles of 12, 14 and 15 characters total 41 and are rejected [I]; shorten any one by a character and they fit.

Sources: F414

#### BytePlus tokens and Dreamina Seedance
Tokens for the Dreamina Seedance video model are bought on the BytePlus website, which also handles billing and invoices [M]. BytePlus tokens are currently not available in the United States or Canada [M]. Advertisers in those two countries therefore cannot use that route; check the access page for your account before planning around it [I].

Sources: F413, F415

### 2.7 Auto-fix, Smart Multi Ad Text and destination links

#### Auto-fix

Auto-fix is a Smart+ feature that scans creative for problems and offers repairs. Smart+ is TikTok's automated campaign type, which builds and tunes ads with less manual setup. [I] Rules:
- It applies only to upgraded Smart+ campaigns. [M]
- For non-Spark Ads it includes copyright detection, dimension fix and resolution fix. For Spark Ads it offers only copyright detection and is rolling out to select customers. [M] The dimension fix is currently available only for non-Spark Ads. [M]
- It runs for non-Spark Ads when the creative comes from the creative library, and for Spark Ads when it comes from TikTok posts. [M]
- Copyright detection flags music with commercial copyright and suggests popular TikTok music replacements. A copyright notification can be ignored if you hold the commercial usage rights. [M]
- Auto-fix all fixes every detected issue in one click. [M]
- Edits apply only to the ad group the creative was created under. [M] Fix in editor replaces the creative asset rather than creating a new one. [M] Issues can also be fixed manually in the Ads Manager Video Editor. [M]

Decision it drives: if you hold the music rights, ignoring the music warning keeps your original; otherwise accepting the swap avoids a copyright problem. [I]

Sources: F32, F33, F291–F299

#### Smart Multi Ad Text (Search campaigns)

Smart Multi Ad Text lets you enter up to five headlines (titles) per ad, and TikTok tests combinations over time. [M] In standard campaign creation, you can add up to five total lines of ad text using the +Add button. [M] Additional titles are used only in Search delivery, and different viewers may see different titles. [M] With Spark push in Search campaigns, only Title 1 is pushed to the TikTok profile. [M] If the feature does not appear in Ads Manager, it is not available to your account at this time. [M]

Why it exists: five headlines gives the system several versions to mix, so you do not choose one wording in advance. [I] See 2.9 for a brand case where multiple headlines reduced fatigue.

Sources: F19, F94, F276, F277, F278, F315

#### Smart Multi Ad Text preview
When several titles are entered in Smart Multi Ad Text for Search Ads campaigns, the ad preview shows all of them [M]. This helps you check each title before launch, but it does not show which one a viewer will get [I].

Sources: F417

#### Destination Links

A Destination Link is a link attached to a video that sends viewers to your external landing page. [M] Rules:
- Limited to certain customers; needs a TikTok Pixel and a verified TikTok account. [M]
- A submitted link can take about 6 hours to be approved; a link under review cannot be deleted. [M]
- It can be added to a new organic video only in the TikTok app, to an existing organic video only in the desktop TikTok Business Suite (in the app, Business Suite opens from Profile, then Menu), and to a Spark Ad only through Ads Manager. [M]
- It cannot be added to an existing Spark Ad. For a new Destination Link Spark Ad, the destination must be set to URL with Organic anchor turned on, and specific choices are required during creation. [M]
- The optimization event for such an ad is Complete Payment for e-commerce and View Content for other industries. [M]
- A video with a Destination Link must use a commercial sound from the Commercial Music Library. [M]
- Each video under one Destination Link can show its own Call to Action. [M]

Sources: F37, F79, F80, F130, F300–F309

### 2.8 Interactive add-ons and special formats

An [**interactive add-on**](14-glossary.md#interactive-add-on) is an extra clickable or animated element layered on a video ad, beyond the video and button. [I] This section covers the add-ons and special formats found; TopView specifications are in module 20.

#### Pop-out Showcase

A Pop-out Showcase makes a product image pop out over the video. Rules:

| Item | Rule |
|---|---|
| Video length | At least 8 seconds, suggested more than 15 [M] |
| Timing | The help page words this as: appears only within 3 seconds after the ad starts and at least 5 seconds before it ends [M] |
| Content match | Element must match the ad's product or element in SKU (stock-keeping unit, a product's exact variant) or colour; it should appear while the product is on screen [M] |
| CTA text | Up to 27 English characters or 13 Chinese, Japanese or Korean characters; no emojis or special characters [M] |
| Links | No links in the ad caption [M] |
| Position | Between X 125–515 and Y 200–710 [M] |
| Angle | No pop-up angle limit; from 0 or 180 degrees it spins to 0 degrees counter-clockwise [M] |
| Overlap | Element resizes automatically to avoid the caption [M] |
| Avoid | Bar codes, stock codes and social media IDs in the element [M] |

The timing wording is ambiguous. The most consistent reading is a 3-second margin at the start and a 5-second margin at the end, because 3 plus 5 equals the 8-second minimum length. [I] Under that reading, in a 20-second video the element can appear between second 3 and second 15 (20 minus 5), and in an 8-second video only at second 3. [I] Confirm in Ads Manager before relying on it.

Sources: F148, F341–F351

#### Story Selection

Story Selection lets viewers choose between two sub-videos. Set it up by selecting the Premium add-on in Ads Manager. [M] It needs Sub-Video A and Sub-Video B plus a topic. [M] It can be set under Reach, 6-second Focused View, Traffic, or App Promotions (App Promotions only if the account is allowlisted). [M] The main video can be uploaded from the Asset Library or used as a Spark Ad. [M] Sub-videos cannot come from the asset library or the organic video, so they must be uploaded. The sub-video cover defaults to the video's first frame unless you upload a custom cover. [M]

Sources: F83, F84, F85, F143, F408, F409

#### Catalog, travel and dynamic formats

A catalog is a structured product list the platform reads to make ads automatically. [I]
- Dynamic formats is turned on per ad when creating a Catalog Ad, and is included automatically in Smart+ Catalog Ads campaigns. [M]
- Smart Automotive Ads can use a multi-link CTA and sort/filter pages to send users to relevant inventory. [M]
- Travel cards slide over the video. A card appears 2 seconds after the ad shows or the video plays, and cards start auto-sliding at a 4-second interval. The single video option shows up to 10 cards. [M] Keep text out of the lower left corner. [M]
- Card text fields: title is taken from the catalog field name, limited to 40 characters and wrapping after 20. [M] Primary text is limited to 20 characters (longer text is cut with ellipses) and can show Discount or Custom Label; it stays blank if neither is selected. [M] Custom Label primary text comes from catalog field Custom_Label_0. [M] For Discount, sale_price must be lower than price or the card shows 0% off. [M] Hotel secondary text can show Rating or Custom Label; Custom Label comes from Custom_Label_1, which is also the source for flight and destination secondary text. [M] Character limits are approximate and vary by language. [M] Primary text, title and secondary text should not repeat each other. [M]
- Price display: when a discount is detected the card shows sale_price with the original struck through; with no sale_price it shows only the price. [M]
- The card's CTA button comes from campaign settings and sends users to the URL in the catalog field link. [M] Primary text, secondary text, price display and CTA colour can be customized at campaign creation. [M]
- Update travel creatives regularly to maintain performance. [M]

Worked example: catalog price 200 and sale_price 160 shows 160 with 200 struck through; if sale_price were 220, it is not lower than price and the card shows 0% off. [I]

Sources: F52, F55, F93, F216, F217, F275, F279–F287, F314, F316–F327, F324, F325

#### Instant Pages

Instant Pages support TikTok and TikTok Pangle placements, Non-Spark and Spark Ads formats, and Display Card and Gift Code Card cards. They work with the Auction and Reach & Frequency buying types and with Traffic, Website conversions, Reach and Video views objectives. [M] Split testing is supported, and the Website promotion type applies only to the Traffic and Conversions objective. [M]

Sources: F139, F361, F381

#### Instant Pages speed
An Instant Page (a fast-loading page opened inside TikTok) loads up to 11 times faster on TikTok than a standard web page [M]. This is the platform's own claim; no page found gives the test conditions.

Sources: F432

#### Prime Time

Prime Time is a premium in-feed sponsorship: up to 3 sequential video ads from the same brand to the same user in a selected 15-minute window on a selected day. [M] They are shown in sequence within the first eligible ad experience the user gets in that window, and some users may see fewer than 3 because availability varies by session. [M] It supports video creative and can support Spark Ads, and currently supports broad audiences such as All or 18+. [M] Availability is quota-restricted and depends on market, date and 15-minute slot; it is only for qualified customers in select markets, and may vary by local policy and industry. [M] To reserve, contact a TikTok sales representative. [M]

Sources: F8–F18

#### TopView self-serve booking (summary)

Your account must be eligible and have the right permissions; if TopView is not visible, contact a TikTok representative. [M] Choose the Reservation buying type, Reach objective and TopView campaign type. [M] Campaign Forecaster shows available inventory and estimated CPM (cost per thousand views) for the chosen dates, market and audience; you may preview the ad by QR code or User ID before purchase. [M] Review the reservation and click Purchase. [M] Cancellation terms apply, deletion may be restricted near launch, and some changes cannot be made once preloaded or live. [M] Format specifications are in module 20.

Sources: F329–F337

### 2.9 Creative fatigue and refresh

[**Creative fatigue**](14-glossary.md#creative-fatigue) is the decline in an ad's results after the same people have seen it many times, so each further showing earns less. [I] The pages found give no numeric threshold (such as a frequency level or a percentage drop in click-through rate) that marks fatigue, and no platform definition. Any threshold you see should be read as a creator's rule of thumb (see the claims tables).

What the platform sources do say:
- In the Neonail Smart+ case (2.11), the brand learned that using multiple headlines reduced ad fatigue and increased performance. [M]
- For travel ads, update creatives regularly to maintain performance. [M]
- Smart Multi Ad Text, Auto Mode variations and image/video generation (2.5, 2.7) all produce several versions cheaply, which is one way to keep new creative flowing. [I]
- Research sources for fresh ideas: Creative Center Top Ads, the Social MCP Server's trends and benchmarks, and top organic videos found through the TikTok for Business MCP Server (2.1). [M]

Refresh checklist built from what is known: (1) check results by creative, not only by ad group; (2) add new headlines; (3) generate or edit new versions of the opening; (4) test the new version against the old with a split test (2.10) so that a change you credit to freshness is not just noise. [I]

Sources: F22, F112, F326, F355, F359

### 2.10 Creative testing and split tests

A [**split test**](14-glossary.md#split-test) runs two ad groups against each other where one setting differs, so any difference in results can be pinned on that setting. [I] The platform designs it as an A/B test with a 90% confidence rate. [M] Each audience group sees only one ad group, so the two groups do not compete for the same people. [M]

Level: this section describes the Ads Manager flow of the Create a Split Test page (January 2026). The split test toggle is set when you create a campaign, and the system compares the two ad groups on the Key Metric. [M] The Custom option is a campaign-level test (Split Testing page, January 2026); the About custom split testing page (January 2026) says it compares two campaigns, starts setup in the campaign list and lets you view all split tests in Experiment Manager. [M] Experiment Manager (Alpha, April 2026) works at campaign level: you create two campaigns and upload their Campaign IDs as Campaign A and Campaign B; see [10](10-measurement.md) section 2.7. [M] The pages do not say whether the Alpha Campaign-ID flow is the same as the Custom option. [I]

#### How to design one

1. Create it with the split test toggle when creating a campaign in Ads Manager. [M] A dedicated iOS 14.5 campaign cannot be edited to add a split test; the option is greyed out. [M] Choose the testing variable (for example the creative). A Custom option tests a combination of variables at campaign level. [M]
2. Pick the Key Metric, the number used to compare the two ad groups and pick the winner. [M] Decide this before the test starts, because the winner is judged on the metric chosen at the start. [M]
3. Set the schedule to at least 7 days so the system collects a useful sample; 7 days is also the recommended minimum for the most reliable results, and a test can run at most 60 days (Split test best practices page, November 2026; the Create a Split Test page states no maximum). [M]
4. Set a budget that gives an estimated power value of at least 80%. [M] Power is the chance that the test detects a real difference if there is one. [I] The tool shows the estimate; the pages found do not give a formula.
5. Do not change settings after the test starts. A running split test cannot change its testing variable or ad information, and edits make the system relearn. [M] If you must edit control variables, apply the same edit to both ad groups, and allow an extra 7 days and extra budget to pick a winner. [M] Changing an ad group after the start may affect results or send it back into review. [M]

#### How to read results

- Open results by hovering over the ad group name, clicking View Data, then Split Test. [M]
- A winner is selected and verified only if results are statistically significant. [M] The winner is chosen on the key metric, shown at 90% confidence. [M] Statistically significant at 90% means that if the two versions were truly equal, a difference this large would appear by chance only about 1 time in 10. [I]
- iOS14 dedicated split-test campaigns may take up to 72 hours for conversions to appear. [M]
- A paused or auto-paused loser: an ad group can be paused manually or automatically when the system picks a winner. [M] Best practice is to wait for the system to pick the winner before pausing the other one, and to pause the ad group to run the winner afterward. [M] Choose Pause This Group Only or Pause Both in the pop-up; when one group is paused its budget moves to the active group, and audiences see only the active group. [M]
- At the end you can continue running the winner with one click. [M]

Worked example [I, illustrative numbers]: two ad groups, each with $50 per day, run 7 days, so $350 each and $700 in total. Group A (new hook) gets 35 conversions and Group B (old hook) gets 28. Cost per conversion is $350 / 35 = $10.00 for A and $350 / 28 = $12.50 for B. If the key metric was cost per conversion and the platform declares significance at 90% confidence, A is the winner. If no winner is declared, the correct reading is "no proven difference", not "A is a little better". If you had changed A's text on day 3, you would add 7 days and extra budget before trusting any result.

Common mistakes: changing two things at once (the platform's rule is one variable); ending the test before 7 days; editing one group but not the other; reading a gap as real when no winner is declared.

Other tools that test creative: Smart Multi Ad Text mixes up to five headlines (2.7); for what creators say about ACO and bid-ladder testing, see the claims tables at the end of this part.

Sources: F40, F363–F371, F381–F399, F438, F439, F440, F441, F442

#### Dedicated iOS 14.5+ campaigns
A dedicated iOS 14.5+ campaign is a campaign set up specially for iPhone traffic after Apple's privacy changes. At ad group level, its dedicated-campaign toggle cannot be turned off, so a dedicated campaign cannot be converted into a normal one [M]. If you need a normal campaign, create a new one instead [I].

Sources: F416

### 2.11 Case studies

These are platform-published success stories. They are marketing pages, so treat them as examples of what is possible under stated conditions, not as expected results. The Neonail page itself says it is for information only and that past performance does not predict future results. [M]

#### Neonail Smart+ versus manual campaign

Conditions: the brand ran the test with Spark Ads and Smart+, comparing Smart+ with its usual strategy. Both campaigns used a mix of brand videos, in-house UGC (user-generated content) and influencer assets. [M] The Smart+ campaign used 9 video assets, a website conversions objective, a value-based setting and 5 ad texts, targeted to Germany. [M] The manual comparison campaign used 5 video assets and 4 static creatives, a website conversions objective and 2 ad groups (Broad and Lookalike), targeted to German women of all ages. [M] Note the conditions differ, so the comparison is not a one-variable test. [I]

Results: 76.83% more conversions, 22.99% lower CPA (cost per action, the cost for each desired action) and 31.16% higher ROAS (return on ad spend, revenue divided by spend) in the headline; the body text gives ROAS as 31.6%, so the page disagrees with itself by a small amount. [M] The Smart+ campaign also showed a 50.35% increase in CTCV (click to conversion). [M] Lesson stated by the brand: multiple headlines reduced fatigue and raised performance. [M]

Sources: F88, F89, F90, F268, F313, F355, F402, F403, F404

#### Lead generation cases

- Dental clinic chain: cost per lead 20% lower and conversion rate up 15% (as of 21 April 2026). [M]
- German language centre in Vietnam: cost per lead 54% lower, conversions up 57%, conversion rate up 22% (21 April 2026). [M]
- KOKO aesthetics: more than 500 form submissions and more than 10 thousand clicks, with CPA 15% lower (8 August 2025). [M]
- IDP Education: cost per conversation through TikTok direct messages 60% lower, 31% lower than other ad channels, and total conversations up 2.5 times (25 July 2024). [M]

The pages found state no creative details for these cases, so they do not show which creative choice caused the result. [I]

Sources: F1, F2, F3, F4, F5, F6, F405

#### Other case-study details
- A German nail-care brand campaign targeted women of all ages across Germany, using a seasonal approach built on spring products [M].
- A dental clinic chain in Vietnam reached a 50% qualified lead rate with direct message ads (April 2026) [M].
- The education consultancy IDP Education gained more than 500 customers through a lead generation campaign (July 2024) [M].

These are the platform's own showcased results; no page found gives the budgets or the comparison used.

Sources: F410–F412

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

These are creator-video claims. They are claims to test, not advice. Every row is a video claim, with the date of the video not stated unless noted.

#### Hooks, length and benchmarks (relates to 2.1)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "How To Use TikTok Ads (Cut Ad Spend in Half)", date not stated | Ad videos should be vertical, phone-shot, with sound on, and hook viewers within the first 2 seconds [S] | Two versions of one video that differ only in the first 2 seconds, same audience and budget; compare view rate and cost per result | Partly consistent with platform advice; no platform page found gives a 2-second rule |
| Same video | Best ad length is 21 to 34 seconds, with a 280% lift over other lengths (figure quoted in the video, not verified) [S] | Split test three lengths of the same story, 7 days or more | No platform page found gives a best length or this figure |
| Creator video "TikTok Creative Center Guide: How to Mine Top Ads", date not stated | Top Ads in Creative Center can be filtered by region, industry and objective to find matching benchmarks [S] | Apply the filters and note the benchmark range | Agrees with the tool's described purpose; no page detail found |
| Same video | Key frame analysis shows second-by-second performance graphs on a 0 to 100 scale to locate peak engagement moments [S] | Open one top ad's graph; check if your own hook matches the peak timing | Not described in the platform pages found |
| Same video (opinion) | Briefs built from raw likes, without click-through-rate percentiles, can produce viral ads that do not convert [S] | Make one brief from likes and one from CTR percentile; compare cost per conversion | No platform statement |
| Creator video "My $164k/m TikTok Ads Strategy (Bid Ladders A-Z)", date not stated (opinion) | Turn off public display in Creative Center during setup so competitors cannot see your active creatives [S] | Check Asset Authorization at ad level | Partly right: Top Ads appearance depends on the Asset Authorization tick or pop-up approval; a private video becomes public once used in a campaign regardless |

Sources: F45, F46, F48, F49, F50, F86, F87

#### Fatigue and refresh (relates to 2.9)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "How To Overcome TikTok Ad FATIGUE", date not stated (own test) | Replacing or cutting the first 2 to 3 seconds made fatigued videos perform like new ads [S] | Replace only the opening of a fatigued ad; run old and new side by side as a split test | No platform page found on this |
| Same video (own test) | Changing the background soundtrack led to the ad being pushed like new content [S] | Swap only the music; mind music copyright rules from Auto-fix | No platform statement; Auto-fix flags commercial-copyright music |
| Same video (own test) | Adding or restyling captions inside the video extended a working ad's life [S] | Add captions burned into the video (not the ad text field) | Platform: ad text captions on non-Spark ads use one fixed white font; this claim is about captions inside the video itself |
| Same video (own test) | Duplicating a winning ad into a new ad set gave it a new ad ID and new audience reach [S] | Duplicate with identical creative; compare reach and cost per result against the original | No platform statement |
| Creator video "2026 TikTok Spark guide: creator authorization, setup and multi-account management", opinion | Pause the campaign at once if ad engagement falls 20% versus the previous week [S] | Track week-over-week engagement; check whether the drop persists for several days before pausing | No platform threshold found |

Sources: F43, F44, F180, F352, F400

#### Spark Ads behaviour (relates to 2.3)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "TikTok Spark Ads Tutorial (2026)", date 2026 | Likes, comments, saves and shares generated by Spark Ads count toward the original organic post [S]; a second video (Spark guide, 2026) says they keep growing while the post runs [S] | Note counts on the organic post before and after starting a Spark Ad | Consistent with the platform rule, except that posts in Show through ads only mode get no organic views |
| Same video | To run Spark Ads, connect your own account or enter an influencer's 8-to-16-digit authorization code [S] | Check the code you receive | Platform pages found do not state the code length |
| Same video | Spark Ads let you change the CTA button, landing page URL and product cards but keep the original post description [S] | Edit those fields in a test ad and check the live ad | No platform page found says this |
| Creator video "$0-$1k/Days With TikTok Ads (Case Study)", date not stated (own test) | Turning comments on may raise conversions only if the advertiser actively replies; turn them off if nobody monitors them [S] | Run one ad with comments on and replies within a set time, one with comments off | Platform pages describe who can reply (2.4) but give no effect on conversions |

Sources: F149, F150, F151, F152, F153, F229

#### Testing structure and automation (relates to 2.10)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "ACO TikTok Ads Flywheel", date not stated | ACO builds ad variations for testing from 3 creatives and 3 copies [S] | 3 creatives times 3 copies gives 9 combinations [I]; check how many variants appear | The video quotes the platform; no platform page found describes ACO |
| Creator video "My $164k/m TikTok Ads Strategy (Bid Ladders A-Z)", date not stated (own test) | Turn on ACO so the platform tests several headlines and video combinations [S] | Compare an ACO ad group with a manual one at equal budget | Related to Smart Multi Ad Text, which tests up to five headlines |
| Same video (own test) | Test no more than 3 to 4 creatives inside one bid ladder structure [S] | Compare results with 3 versus 8 creatives at equal budget | No platform statement |
| Creator video "How To Use TikTok Ads (Cut Ad Spend in Half)", date not stated | Do not pause campaigns during the 7-day learning phase, as pausing can erase optimization data [S] | Compare a paused-and-restarted campaign with an untouched one | Platform: editing a running split test makes the system relearn; the learning-phase wording is not on the pages found |
| Creator video "How to Create TikTok Ads Lookalike Audiences + Testing Strategy", date not stated (own test) | Put 3 to 4 winning creatives in lookalike ad groups and use lookalikes for scaling, not for creative testing [S] | Test the same creative in broad and lookalike groups; compare | No platform statement |
| Creator video "TikTok Ads 5X ROAS Lookalike Audiences Tutorial", date not stated (opinion) | Use a clear offer such as 50% off with free shipping, paired with a Shop Now button [S] | Split test offer wording only | No platform statement |

Sources: F42, F47, F312, F353, F354, F401

## 5. What is not known

- No platform page found explains how creative quality changes who sees an ad or its cost.
- No platform page found gives a general table of in-feed video specifications (ratio, length, file size, file type) or image specs outside Global App Bundle; check the format's page in Ads Manager.
- No platform page found defines creative fatigue or gives a number (frequency, drop in click-through rate) that signals it.
- The length of a Spark Ads authorization code is not stated on the pages found.
- The Symphony Auto Mode time is given as about 5–6 minutes in the page text and about 5–10 minutes in its comparison table; the page disagrees with itself.
- The Neonail case page gives ROAS lift as 31.16% in the headline and 31.6% in the body text.
- Whether Symphony Agent videos use credits at one per second is not stated for the Agent specifically; the per-second rule is stated for video generation.
- The pop-out element timing sentence is ambiguous (see 2.8).
- The pages found give no creative details for the lead-generation cases, so the cause of the results is unknown.
- The power-value calculation for split test budgets is not published on the pages found.
- Exact market lists for Prime Time, Identity and Destination Links are not stated; the pages say only "select markets" or "certain customers".
- No page found gives the conditions behind the "11 times faster" Instant Page figure, or the budgets and baselines behind the showcased lead-generation results.
- The comment pages found do not say whether a liked comment can be un-liked, or whether a blocked-word comment can be released.
- No page found says when BytePlus tokens may become available in the United States or Canada.

## 6. Check yourself

1. Why can a campaign with a perfect audience, budget and bid still perform badly?
   **Answer:** Those are setup the viewer never sees. The viewer sees only the creative (video or image, text and button), so a weak creative loses attention regardless of setup.
2. A 1080 by 1920 pixel video has what aspect ratio, and what kind of screen is that?
   **Answer:** 1080:1920 reduces to 9:16, a tall phone screen held upright.
3. A creator authorizes a post for 30 days starting 1 March. Your ad on it is scheduled to run to 15 April. What happens and what do you do?
   **Answer:** You get the "authorization ends before the ad's end time" error, because 30 days ends about 31 March. The creator must extend or reissue the authorization.
4. Why must you finish editing a post's caption before you authorize it as a Spark Ad?
   **Answer:** After authorization the caption can no longer be edited. The ad points at the live post, so the approved caption is the one people see.
5. You generate a 20-second video in Symphony. What does it cost, and what happens if you run out of credits?
   **Answer:** One credit per second, so 20 credits, shown before you start. If the balance is empty, video generation that needs credits is blocked until the weekly refresh on Monday at 12:00 AM UTC. Unused weekly credits do not roll over.
6. Does the AI-generated label on Symphony exports mean you can skip checking disclaimer rules for your industry?
   **Answer:** No. The pages found do not say the label replaces those checks. A disclaimer is also mandatory for AI-generated, synthetic or manipulated media, with the narrowing noted in section 2.6 (Spark Ads, listed conditions).
7. Three clickable disclaimer link titles have 12, 14 and 15 characters. Are they accepted?
   **Answer:** No. They total 41 and the limit for all three together is 40. Shortening any one by a character fits.
8. What does the platform say marks creative fatigue, and how should you treat a threshold you read elsewhere?
   **Answer:** The pages give no numeric threshold and no platform definition. Treat any threshold as a creator's rule of thumb, not a platform rule.
9. In a split test, group A (new hook) costs $10.00 per conversion and group B (old hook) costs $12.50, but the platform declares no winner. What is the correct reading?
   **Answer:** "No proven difference", not "A is a little better". A winner is selected only when results are statistically significant at 90% confidence.
10. You change group A's text on day 3 of a split test. What should you do?
    **Answer:** A running test should not be edited. If you must, apply the same edit to both groups and allow an extra 7 days and extra budget before trusting any result.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): the creative is one of the things the delivery system works with, alongside audience, budget and bid.
- [03 — Campaign structure](03-campaign-structure.md): ads live inside ad groups; a split test is switched on when you create a campaign and compares two ad groups, while Experiment Manager tests compare two campaigns (section 2.10).
- [07 — Catalog and commerce](07-catalog-commerce.md): catalog, travel and dynamic formats build on the formats and text rules here.
- [20 — Awareness and reach](20-awareness-reach.md): TopView specifications are covered there.
- [23 — Creators and branded content](23-creators-branded-content.md): creator posts become ads through Spark Ads and authorization codes.

## 8. Changelog

What changed in this module after its first check, newest first. The same rows, with those of the other modules, are in [15 — Sources and changelog](15-sources-changelog.md), section 7.

### 2026-12-17: catch-all sub-sections moved to their topics (T-15)

No sentence, number or tag changed; only headings did, where shown. No section number changed, and the link `15-sources-changelog.md` uses into this module (`#5-what-is-not-known`) still works.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 06: Managing comments on ads | 2.12 Further details from the platform's pages | Section 2.4, after "Managing comments on ads"; heading now "Managing comments on ads: actions in Ads Manager" | none: moved, text unchanged |
| 06: Disclaimers: link title limit | 2.12 Further details from the platform's pages | Section 2.6, after "Translate and dub" | none: moved, text unchanged |
| 06: Spark Ads: caption is locked | 2.12 Further details from the platform's pages | Section 2.3, after "Common errors and fixes" | none: moved, text unchanged |
| 06: Symphony Creative Studio: content limits and tips | 2.12 Further details from the platform's pages | Section 2.5, after "Symphony Agent" | none: moved, text unchanged |
| 06: BytePlus tokens and Dreamina Seedance | 2.12 Further details from the platform's pages | Section 2.6, after "Disclaimers: link title limit" | none: moved, text unchanged |
| 06: Dedicated iOS 14.5+ campaigns | 2.12 Further details from the platform's pages | Section 2.10, after "How to read results" | none: moved, text unchanged |
| 06: Smart Multi Ad Text preview | 2.12 Further details from the platform's pages | Section 2.7, after "Smart Multi Ad Text (Search campaigns)" | none: moved, text unchanged |
| 06: Instant Pages speed | 2.12 Further details from the platform's pages | Section 2.8, after "Instant Pages" | none: moved, text unchanged |
| 06: Case-study details not placed elsewhere | 2.12 Further details from the platform's pages | Section 2.11, after "Lead generation cases"; heading now "Other case-study details" | none: moved, text unchanged |
