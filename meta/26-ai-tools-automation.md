# 26 — AI tools and automation

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (second sub-section headings renumbered, text unchanged); 2026-12-05 (7 statements that said something was not known corrected from platform pages)

**Where this sits:** The earlier modules explain how ads are chosen, built and measured by a person working in Ads Manager. This module covers the newer ways to do that work without a person clicking: an AI assistant or a script that manages ads, and an AI agent that answers customers' messages.
**Read first:** [01 — The system model](01-system-model.md), [07 — Catalog and commerce ads](07-catalog-commerce.md), [08 — Leads and messaging](08-leads-messaging.md), [13 — Policy, privacy and account health](13-policy-privacy.md)
**After this you can:**
- Tell the Meta AI and automation tools apart and say which credentials each one needs.
- Connect an AI client or the Ads CLI to an ad account and limit what it may change.
- Check whether a business can run the Meta Business Agent, and turn it on without breaking existing message routing.
- Configure the agent's instructions, knowledge, versions and handover to a human.
- Test an agent before customers see it, and read the common error messages.

## 1. The idea in plain words

Imagine you have a very fast assistant who never sleeps. You tell it, in ordinary words, "make a new campaign for the autumn range, but keep it paused until I look at it", and it does the clicking for you. That is the first half of this module: connecting an AI program you already use, such as a chat assistant, to your ad account so it can read your ads and, if you allow it, create or change them. A second route does the same job from a terminal window, where a script can repeat the same steps every week.

The catch is that the assistant does exactly what your permissions allow, and it does not stop to ask. So the skill here is not "how to connect" but "how to limit". You sign in the proper way, you give the connection only the accounts it needs, you start with read-only questions, and you set rules on the account itself, such as "never raise a budget above this amount", so the account refuses a bad request even if the assistant is fooled or makes a mistake.

The second half is a different product with a similar vocabulary. The Business Agent does not touch your ads. It sits on a business's WhatsApp number or Instagram account and answers customers: it can look up products, hold a basket, check an order and pass the chat to a person. To do this well it needs three things from you: clear written instructions, reliable facts to answer from (your own systems, not its memory), and sensible handover rules. Before it faces real customers you test it with your own phone number, and you keep every important rule in your server code, because text instructions are advice, not enforcement.

A beginner should care because both halves move fast and are available only to some accounts. A wrong setting can change spend or message real customers. A careful setup is what makes this useful instead of risky.

### Key terms used in this module

- [**AI agent**](14-glossary.md#ai-agent): a program driven by an AI model that decides which actions to take instead of only answering; it can call anything its granted permissions allow, without asking first. [M]
- [**agentic**](14-glossary.md#agentic): describes software that takes steps on its own rather than just replying. [I]
- [**MCP**](14-glossary.md#mcp) (Model Context Protocol): a shared standard that lets an AI program talk to an outside service in a fixed way. [I]
- [**MCP client**](14-glossary.md#mcp-client): the AI program you use, for example Claude Code, ChatGPT, Cursor or Codex. It counts as supported on a Meta server only if that server's page lists it. [M]
- [**MCP server**](14-glossary.md#mcp-server): the service that exposes tools to the client. Meta hosts the ads MCP server at https://mcp.facebook.com/ads. [M]
- [**tool call**](14-glossary.md#tool-call): one request an agent makes to one named tool on a server, such as listing the ads in an account. [I]
- [**Ads CLI**](14-glossary.md#ads-cli): a terminal program that authenticates with a system user access token and calls the Marketing API; creations start PAUSED. [M]
- [**connector**](14-glossary.md#connector): two meanings. "Ads AI connectors" are the ads MCP server and the Ads CLI, which let an outside AI manage ads. A Business Agent connector is a stored link from the Business Agent to your own HTTP API or remote MCP server, where the agent is the client. [M]
- [**Business Agent**](14-glossary.md#business-agent): Meta's AI agent that answers customers on a WhatsApp Business phone number or an Instagram business account; it is separate from the ads tools. [M]
- [**OTP**](14-glossary.md#otp) (one-time passcode): a short code sent to the customer and typed back to prove who they are before the agent acts for them. Phone number match alone is not verification. [M]
- [**routing**](14-glossary.md#routing): the setting that decides which integration is primary, meaning it receives new or idle conversations, for each entry point. [M]
- [**thread control**](14-glossary.md#thread-control): decides, for one conversation, which participant owns it and may reply; actions are `pass`, `release` and `take`. [M]
- [**knowledge source**](14-glossary.md#knowledge-source): information given to the agent to answer from instead of the model's general knowledge: business info, FAQs, files and websites. [I]
- [**configuration version**](14-glossary.md#configuration-version): a saved, unchangeable snapshot of the agent's instructions; the phone number serves one version, and editing creates a new one. [M]
- [**partner attribution**](14-glossary.md#partner-attribution): telling Meta that an API call was made for a client by a given partner, using the `x-meta-partner-id` header; it changes no permissions. [M][I]
- [**system user**](14-glossary.md#system-user): a non-human identity in Business Settings, used so automation does not depend on one employee's login. [M]
- [**prompt injection**](14-glossary.md#prompt-injection): hidden text in content an agent reads (an email, a page, a customer message) that tries to give it new instructions. [I]
- [**draft mode**](14-glossary.md#draft-mode): a setting that saves new campaign work for review before it is published. [M]
- [**allowlist**](14-glossary.md#allowlist): the list of test consumers the agent answers while `ai_audience` is `ALLOWLISTED_ONLY`. [M]

## 2. Mechanics

### 2.1 What the AI and automation tools are

Meta offers several different tools that are all described with the words "AI", "agent", "MCP" or "connector". They do different jobs, are set up in different places and need different credentials. This section gives a map first; the later sections go into each tool.

#### The vocabulary

- An [**AI agent**](14-glossary.md#ai-agent) is a program driven by an AI model that decides which actions to take, rather than only answering a question. A person's request ("pause my weakest ad set") is turned by the agent into one or more actions. Meta's help pages warn that an AI agent can call anything your granted permissions allow, without asking you first [M]. Describing software that behaves this way is what people mean by [**agentic**](14-glossary.md#agentic): the software takes steps on its own, not just replies [I].
- [**MCP**](14-glossary.md#mcp) (Model Context Protocol) is a shared standard that lets an AI program talk to an outside service in a fixed way [I]. It has two sides. An [**MCP client**](14-glossary.md#mcp-client) is the AI program you use (for example Claude Code, ChatGPT, Cursor or Codex). An [**MCP server**](14-glossary.md#mcp-server) is the service that exposes tools to that client. Meta hosts the ads MCP server at https://mcp.facebook.com/ads and says it works with any MCP-compatible AI agent [M]. Meta's MCP documentation page is not itself a server; you add a server's URL to your client instead [M].
- A [**tool call**](14-glossary.md#tool-call) is one request an agent makes to one named tool on a server, such as "list the ads in this account" [I]. Tool names appear in Meta's pages, for example `ads_get_field_context` and `ads_get_ad_entities` (see 2.3).
- The [**Ads CLI**](14-glossary.md#ads-cli) (command-line interface) is a program you run in a terminal. It authenticates with a Meta system user access token and calls the Marketing API for you [M]. A system user is a non-human identity in Business Settings, used so that automation does not depend on one employee's login [M].
- The word [**connector**](14-glossary.md#connector) has two meanings in Meta's pages, and mixing them up causes confusion.
  1. "Ads AI connectors" is Meta's name for the family of tools that let an outside AI manage ads: the ads MCP server and the Ads CLI. Meta says its connectors let an agent create and edit ads, ad sets and campaigns from natural language, and that the MCP connector needs no developer credentials, API setup or coding [M].
  2. A Business Agent connector is a stored link from the Meta Business Agent to an outside system, either an HTTP API or a remote MCP server, such as an order-management or CRM system [M]. Here Meta's agent is the client and your system is the server: the direction is reversed compared with meaning 1.
- The [**Business Agent**](14-glossary.md#business-agent) (Meta Business Agent) is an AI agent that answers customers' messages on behalf of a business. The documented entities it runs on are a WhatsApp Business phone number or an Instagram business account [M]. It is a separate product from the ads tools: it talks to customers, not to Ads Manager.

#### Map of the tools

| Tool | What it is | Who or what it talks to | Credentials | Main use |
|---|---|---|---|---|
| Ads MCP server (https://mcp.facebook.com/ads) | Hosted MCP server for ads | Your AI client, on one side; your ad accounts and catalogs, on the other | OAuth sign-in (a person) or a system user token for scheduled automation [M] | Create, edit and read ads from an AI assistant |
| Ads CLI | Terminal program | You or a script, then the Marketing API | System user access token in a `.env` file or environment [M] | Scripted ad management, repeatable recipes |
| Developer Tools MCP server | A separate Meta MCP server | Your AI client | Per its own server page | Mostly read-only developer information; see the evidence block below |
| Meta AI business assistant (in Ads Manager) | Meta's own in-product assistant | A person inside Meta's tools | The person's own Meta login | Reported to answer questions and create or edit boosts; see the hypotheses block below |
| Meta Business Agent | AI that handles customer chats | Customers on WhatsApp or Instagram | Access token for its configuration APIs; the business's own WhatsApp number | Answer customers, take orders, hand over to humans |
| Business Agent connector | Stored link from the Business Agent to your system | Your HTTP API or remote MCP server | API key, OAuth client credentials, or none [M] | Let the agent read live data (stock, orders) or act |

#### Why these tools exist and how they relate

Each tool answers a different question [I]:

- "I want to manage my ads from the AI tool I already use" leads to the ads MCP server.
- "I want to run repeatable, scripted changes" leads to the Ads CLI.
- "I want a robot to answer my customers" leads to the Business Agent.
- "I want that robot to check my stock or orders" leads to Business Agent connectors.

A few facts apply across the family:

- Meta's ads help page says some of these features appear only for accounts that have access, and not every account may yet have access to all connector tools [M]. Treat availability as limited and changing as of December 2026.
- Every action an agent takes for you must be authorized through the AI agent permissions, and Meta's help page says the ads MCP server enforces the agent rules that have been set [M].
- Meta's ads help page states that using the ads MCP server by itself does not put an ad account at risk, and that connecting through it does not trigger a ban as long as advertising follows Meta's policies [M]. It also states that connecting an ad account through the ads MCP server is safe [M]. These are Meta's statements about the connection; they do not say that every action an agent takes is safe, which is the reason for the permission and review practices in 2.2 and 2.13.
- Draft mode saves new campaign work for review before it is published [M].

#### What the Business Agent can read

The Business Agent reads text, images, and voice notes (as transcripts), but not video or documents [M]. For a voice note it works from a text transcript and does not hear the audio [M]. When a customer sends a message type it cannot read, the agent is told, so it can say so and suggest another route [M]. A document sent by a customer in a conversation is neither read nor added to the knowledge base (2.8) [M].

Language is automatic: no language setting exists in the APIs [M]. When the agent cannot determine the customer's language, it uses the business's primary language [M]. It can reply in any language its underlying AI model supports, with no fixed list, and English gives the strongest quality [M].

Every capability guide in Meta's documentation assumes the agent is already onboarded on a WhatsApp Business phone number [M]. That means most worked examples in this module are WhatsApp examples; the Instagram parts are called out where they differ.

Sources: F5, F17, F19, F47, F53–F55, F66, F83, F90–F95, F105–F106, F112, F159, F163, F200, F201, F213, F230, F255, F291

---

### 2.2 Connect an MCP client to Meta

#### What you need before starting

1. An MCP client that the server supports. A client counts as supported on a Meta MCP server only if that server's page lists it, and some servers support fewer clients than others [M].
2. The server's own page. Each server page lists its URL, any client ID requirement, its permissions and a recommended verification tool [M]. Each server defines its own permissions [M].
3. Access to the feature. The Ads MCP server settings appear only for accounts that have access to the feature [M]. Meta also says the ads MCP server rules are in limited availability, so not every business can use them [M].
4. Agreement to terms. Using a Meta MCP server binds you, and the agent acting for you, to the Meta Platform Terms [M].

#### How sign-in works, and why you never enter an App Secret

Meta MCP servers authenticate with OAuth, and you control permissions from your Meta account settings [M]. OAuth is the standard in which you sign in on the provider's own page and the program receives a limited token, never your password [I]. Meta MCP servers are OAuth public clients that use PKCE (Proof Key for Code Exchange, a method that proves the same program that began a sign-in is the one finishing it, without needing a stored secret) [M][I]. The consequence: you must never enter or share an App Secret, and for Cursor the `CLIENT_SECRET` entry is left out of the auth entry [M].

A client that the server does not recognize cannot register itself automatically: the server declines, and you must use a developer-provided client ID [M]. Use one also whenever the server page requires it [M].

#### Steps

1. Open the server's page and note its URL, permissions, whether a client ID is required, and the list of supported clients [M]. For the ads server the URL is https://mcp.facebook.com/ads [M].
2. Confirm your client is on that list. If it is not, sign-in fails with "Facebook login is currently unavailable", which means the client is not yet supported on that server [M].
3. Add the server URL to your client, using the client's own MCP settings or command.
   - ChatGPT: connectors to remote MCP servers require Developer mode to be turned on [M]. Developer mode enables both read and write tools, so review each tool call before approving it [M].
   - Cursor: register the web callback https://www.cursor.com/agents/mcp/oauth/callback for Cursor on the web, and http://localhost:8787/callback for the desktop app [M]. Leave `CLIENT_SECRET` out [M].
   - Codex app: a server that requires a client ID must be added using the Codex CLI instructions, not the app [M].
4. Complete the sign-in. Codex starts sign-in by itself only when it can find the server's authorization configuration; otherwise run `codex mcp login` [M]. During OAuth you review the requested permissions and, when prompted, choose which assets the agent can access [M].
5. Verify the connection by listing or calling a tool, not by looking at a saved configuration. In Claude Code, `claude mcp list` or `claude mcp get` shows Connected when working or Needs authentication when sign-in is still required [M]. Seeing a saved Codex configuration does not prove authentication; you must still list or call a tool [M].
6. Start with a read-only request (for example, list your ads) before you allow changes, because an agent can call anything your granted permissions allow without asking first [M][I].

#### Tokens, accounts and roles

| Situation | What is used | Notes |
|---|---|---|
| A person using an AI assistant interactively | OAuth sign-in to the MCP server | Permissions controlled in Meta account settings [M] |
| Scheduled or unattended automation | System user token | Not tied to a person who may leave [M] |
| Ads CLI | System user access token with appropriate scopes | Calls the Marketing API; it is the only programmatic authentication Ads CLI supports [M] |
| Business Agent configuration APIs | Bearer access token in the Authorization header | Every endpoint requires it [M]. Managing configuration versions needs a system user token with the `whatsapp_business_messaging` permission [M] |

For the Ads CLI, the system user must have the Admin or Employee role and must be added to every ad account the CLI will operate on [M]. For the MCP server, rule reading needs `ads_read`, `ads_management` or `business_management`, and rule writing needs `ads_management` or `business_management` [M]. Catalog rules need `catalog_management`, `ads_read` or `ads_management` to read and `catalog_management` or `ads_management` to write [M]. Only someone with full control of a business portfolio can set rules for what AI agents may do [M].

Rule calls go to `ads-api.facebook.com`, not `graph.facebook.com`, and use version v25.0; v22.0 is deprecated and auto-upgrades [M].

#### Safe practice at connection time

- Do not grant change permissions to an AI agent that processes untrusted input, because of prompt injection risk [M]. Prompt injection means hidden text in content the agent reads (an email, a web page, a customer message) that tries to give the agent new instructions [I].
- Use separate apps for development and production, and do not give production permissions to experimental agents [M].
- Review and revoke connected MCP servers under Settings, Your Activity, Business Integrations every few months [M].
- You can reduce what an agent can reach without disconnecting by changing permissions in Business Integrations settings [M].

#### Revoking access

To revoke the Meta MCP server's access, go to Settings > Your Activity > Business Integrations on Facebook, select the integration and remove its access [M]. The Ads CLI works differently: it uses a system user access token managed in Business Settings > Users > System Users [M], so you revoke it there.

#### Reconnecting after a problem

- In Claude Code, the `/mcp` panel offers Clear authentication or Re-authenticate for a server [M]. From the terminal, clear stored credentials and start a new sign-in with `claude mcp logout` then `claude mcp login` [M].
- An expired `Mcp-Session-Id` is a different thing from sign-in. The client usually starts a new session on its next request; reconnect if it does not [M].

#### Common mistakes

- Putting an App Secret into a client for a public-client server [M].
- Assuming a saved configuration means you are signed in [M].
- Giving a read-and-write permission to an agent that will read untrusted input [M].
- Treating the MCP documentation page as the server address [M].

Sources: F5, F8–F10, F17–F28, F64–F80, F82, F85, F91, F101, F102, F104, F170, F171, F199, F254, F277, F288

---

### 2.3 Ads AI connectors: managing ads from an agent

#### What an agent can do through the ads connectors

Meta describes the connectors as letting an agent create and edit ads, ad sets and campaigns from natural language [M]. Draft mode saves new campaign work for review before it is published [M]. Meta's ads help page lists these controls, set per ad account or catalog in the Ads MCP server settings [M]:

| Task | Allowed? | Limit or control |
|---|---|---|
| Create campaigns | Yes, if not Blocked | Setting "Create campaigns" to Blocked makes agent requests to create campaigns be denied [M] |
| Edit or set budget | Yes, if not Blocked | Setting "Edit or set budget" to Blocked makes agent requests to change budgets be denied [M] |
| Other agent actions | Each can be set to Allowed or Blocked per ad account or catalog [M] | The help page names these two as examples; no complete list of actions was found |
| Read ad entities | Yes | Call `ads_get_field_context` first to check a field's type, whether it can be filtered, and its allowed values, then call `ads_get_ad_entities` [M] |
| Delete an ad creative | Only if no active ad uses it | Active ads must be paused or deleted first [M] |
| Read or write rules | Needs permissions | See 2.2 |

How the controls fit together [I]: the rules are a gate that sits between the agent and your account. Each action type is Allowed or Blocked. The ads MCP server enforces the rules that were set [M]. A blocked action fails even if the AI client's own permissions would otherwise allow it, because the server, not the client, applies the rule [I].

Worked example [I]: a business sets "Edit or set budget" to Blocked on ad account A and leaves "Create campaigns" Allowed. An agent asked to "raise the daily budget on campaign 12 from 50 to 80" is denied. The same agent asked to create a new campaign in draft mode is allowed, and the new work is held for review before it is published [M][I].

Rules are managed per ad account or catalog, selected in the Ads MCP server settings, and only someone with full control of the business portfolio can set them [M].

#### Reviewing what an agent is about to do

Meta's help page says every action the agent takes must be authorized through the AI agent permissions, and draft mode holds new campaign work for review [M]. Meta's pages for ChatGPT add that Developer mode enables read and write tools, so each tool call should be reviewed before approving [M]. Do not rely on the agent to refuse risky requests; set rules so the server refuses them [I].

#### Connectors inside the Business Agent (the second meaning of "connector")

The Business Agent can be linked to an outside system through a connector. This is configured through an API, not through Ads Manager.

**Objects.** A connector holds a connection (its `base_url`, protocol and authentication). It has tools, each a single operation the agent may call. A connector without tools is never called by the agent [M]. Deleting a tool stops the agent invoking it, and the parent connector and other tools are unaffected [M].

**Connector settings.**

| Setting | Rule |
|---|---|
| `base_url` | Required; the base URL of the external HTTP API or remote MCP server [M] |
| `connector_protocol` | HTTP or MCP; defaults to HTTP if omitted; cannot be changed after creation [M] |
| Name | Letters, numbers and underscores only; no spaces, hyphens or other punctuation; cannot start or end with an underscore or contain two underscores in a row; must be unique among connectors for the same entity [M] |
| Name convention | Name it after the external service, for example `shopify_order_management` or `salesforce_crm`, and give it a descriptive description so the agent knows what the service provides [M] |
| Auth type | Accepted: `OAUTH2_CLIENT_CREDENTIALS`, `API_KEY`, `NONE`. `OAUTH2`, `BASIC` and `CUSTOM` are rejected on create or update [M] |
| `oauth_config` | Required for OAuth; null or missing makes the `upsertOAuth` request fail with HTTP 400 [M] |
| Removing API key credentials | Delete the connector or change its auth type with the update endpoint; `upsertApiKey` cannot remove them [M] |
| mTLS client certificate | Must be PEM-encoded and begin with `-----BEGIN CERTIFICATE-----`; the response shows certificate metadata and PEM content but never the private key [M] |
| Duplicate name | Creating a connector whose name is already used on the same entity fails with HTTP 409 Conflict [M] |
| Required headers | Every connector tool request sends `X-API-Version: 2.0.0` [M]; Meta API endpoints require an Authorization header with a Bearer token [M] |
| `refreshMCPTools` | Discovers the remote MCP tools and keeps the previously successful tool set if discovery fails [M] |
| User sign-in | A connector must have both `auth_config` and `user_auth_injection_config` set when customer sign-in is used [M]. Set the auth injection point at creation, because changing it later means revisiting every dependent tool [M] |

**Tools.**

- Pass the `connector_id` exactly as returned in the `id` field when the connector was created or listed [M]. That `id` is the `connector_id` path parameter used when creating tools [M].
- Each tool needs a name, a description, a `user_auth_required` flag and a `request_definition` [M]. Required body keys are listed in `body.required` [M].
- A tool can accept a `transformation_spec` that trims the response before the agent sees it [M].
- Every parameter node should have a description, because the agent uses it to decide what value to extract [M].
- `entity_id` must be the Facebook Page ID, WhatsApp Business Phone Number ID or Instagram username of the Business Agent [M]. A binding macro must be one of Meta's registered macro IDs, and the macro ID is required when the binding kind is macro [M].
- When `user_auth_required` is true, stored user authentication is injected into the outbound request at runtime [M]. The tool definition itself holds no credential [M].

**Catalog versus connector data.** Catalog data is read as a snapshot, while connector data such as stock levels is read live [M]. Put quantity on hand in the live connector, not in the catalog [M], and decide and document which values live where [M]. Catalogs and products are created in Meta Commerce Manager, not through the Business Agent API [M].

**Logs and health.**

- Connector logs hold only errors that came from the third-party system [M].
- A log query cannot span more than 7 days [M]. If `tool_id` is left out, logs for all tools on the connector are returned [M].
- `avg_latency_s` in connector log stats is mean round-trip time in seconds [M].
- Setting `tool_id` filters connector health to one operation instead of the connector's overall rate [M].
- Monitor each tool separately, for example `resolve_location` and `check_stock`, because they fail for different reasons and a rarely called critical tool can fail without moving the overall rate [M]. Alert on latency as well as failures [M].
- Authentication tools deserve more aggressive alerting than read tools, because their failures are silent and total for the customer [M].

Worked example of per-tool alerting [I]: a connector has 1,000 calls in a day, of which 990 are `search_trip_options` and 10 are `book_trip`. If every `book_trip` call fails, the connector-wide success rate is still 99 percent, so a connector-level alert never fires. A per-tool alert on `book_trip` fires immediately.

**Safest first connector.** Recommendation connectors are read-only, so they are the safest connector to add first [M]. This module covers the commerce flows in 2.10 and login in 2.11.

Sources: F100, F101–F103, F104, F108–F127, F129–F133, F135–F139, F141, F147, F143, F155, F160–F163, F53, F54, F90, F92, F219–F222, F235, F288, F358

---

### 2.4 Ads CLI

The [**Ads CLI**](14-glossary.md#ads-cli) is covered here for setup and safe use. For reading performance numbers with it, see module 24.

#### What it needs

| Item | Rule |
|---|---|
| An ad account | You need an ad account that holds the assets you want to manage [M] |
| An ad account ID | Required by every command; set once as an environment variable or pass it with each command [M] |
| Authentication | A Meta system user access token with appropriate scopes; this is the only programmatic authentication Ads CLI accepts [M] |
| System user role | Admin or Employee [M] |
| Ad account access | The system user must be added to every ad account the CLI will operate on [M] |
| `BUSINESS_ID` | Optional; resolved from the ad account when omitted [M] |
| `APP_SECRET` | Optional; used only by some login and app-scoped flows [M] |
| Where settings live | A `.env` file in the directory where you run the tool [M] |

Settings resolve in this priority order: command-line flags first, then environment variables, then the project `.env` file [M].

Worked example [I]: your `.env` file sets an ad account ID for account A, and you run a command with a flag naming account B. The flag is higher priority, so the command operates on B. Run in a directory with a different `.env` file, the same command can operate on a different account, so check which directory you are in before running anything that changes data [I].

A system user token is not tied to a person, which is why Meta recommends it for scheduled automation [M]. The token is managed in Business Settings > Users > System Users [M].

#### Safe use

- Campaigns, ad sets, creatives and ads are created in PAUSED status unless you change it [M]. A paused ad does not deliver, so a mistaken creation does not spend money until someone sets it active [I].
- Adding `--no-input` and `--force` to a command suppresses all prompts [M]. That also removes the last chance to stop a mistaken command, so reserve it for commands you have already tested on a small scope [I].
- An ad creative update changes only the fields you specify and leaves the rest unchanged [M].
- A creative cannot be deleted while active ads use it; pause or delete those ads first [M].

#### Creating a creative

An ad creative is the combination of the visual, text, destination and call-to-action button that people see [I]. Every Ads CLI creative needs a `--page-id`, the Facebook Business Page that is the ad's identity [M]. Ads CLI uploads image and video files for you when you create or update a creative [M].

| Item | Allowed values |
|---|---|
| Image types | JPG, JPEG, PNG, GIF, BMP, WEBP [M] |
| Video types | MP4, MOV, AVI, MKV, WMV [M] |
| `--call-to-action` | APPLY_NOW, BOOK_TRAVEL, BUY_NOW, CONTACT_US, DOWNLOAD, GET_OFFER, GET_QUOTE, LEARN_MORE, NO_BUTTON, OPEN_LINK, SHOP_NOW, SIGN_UP, SUBSCRIBE, WATCH_MORE [M] |

#### Unattended ("agentic") use

An AI agent can drive the CLI, but that combines two risks: the CLI can change real campaigns, and `--no-input --force` hides every prompt [M][I]. A safer pattern from the facts above: give the system user only the ad accounts needed, keep the default PAUSED status, and review what was created before activating [I].

Sources: F1–F4, F5–F16, F64, F100, F167–F169, F289, F8, F18

---

### 2.5 Measurement through agents: partner attribution and incrementality

#### Partner attribution

[**Partner attribution**](14-glossary.md#partner-attribution) means telling Meta that a given API call was made on behalf of a client by a particular partner, so that Meta can credit that partner [I]. For the Business Agent, you add the `x-meta-partner-id` header with your partner app ID to the API calls [M]. Include it in every Meta Business Agent API call made for the client [M].

What the header does not do:

- It does not change access tokens, authentication or permissions [M].
- API responses do not confirm that attribution happened or report errors for the header [M].
- An invalid value is ignored, and the call is attributed to the calling app [M].

Worked example [I]: an agency app with app ID 123 calls the configuration API for a client, but types the header value `abc` by mistake. The call still succeeds, no error appears, and the usage is credited to app 123 instead of the intended partner. Because nothing in the response tells you, check header values in your own request logs [I].

Phone number requirement: the phone number must belong to an enterprise WhatsApp Business Platform account, managed through a Solution Partner or Embedded Signup, and not the consumer WhatsApp Business app [M].

#### Reading what the agent and its tools did

These endpoints report on the Business Agent. They are not the same as reading ad performance (module 24).

| Endpoint | Rate limit | Date rules | Other facts |
|---|---|---|---|
| Agent Event Insights | 1,000 requests per hour for each app and `entity_id` pair; after that it returns 429 until the limit resets [M] | `start_date` is `YYYY-MM-DD` in Pacific Time, first day included; range at most 30 days counting first and last day [M] | Needs one of the listed capabilities or permissions, including `bizai_wa_enterprise_api_3p_access`, `whatsapp_business_messaging` or `instagram_basic` [M]. Figures update once a day, so the latest day can be incomplete [M]. `avg_e2e_latency_ms` is the average milliseconds from receiving an event to the agent finishing it, across all event types in the range [M]. A `successfully_processed` event means the agent sent its message, not that the customer received it [M] |
| Tool Call Insights | 1,000 requests per hour for each app and `entity_id` pair [M] | `start_date` is `YYYY-MM-DD` in the business time zone, first day included [M] | Reports only tools you registered, under the names you gave them [M]. `avg_latency_ms` is the average milliseconds a tool took to respond, across the timed calls in the range [M] |
| Evaluation | not stated | not stated | `avg_conversation_score` is the average score across evaluated conversations, on a 1 to 5 range [M] |

Arithmetic [I]: 1,000 requests per hour is about 16.7 requests per minute. A 30-day range that starts on 2026-11-01 ends on 2026-11-30, since the first day counts. The two insight endpoints use different time zones (Pacific Time versus the business time zone), so the same calendar date can cover different hours in each [I].

#### Incrementality (what the practitioner article claims)

**Incrementality** means the extra results that happened because of the ads, as opposed to results that would have happened anyway [I]. It is measured with a lift test: a holdout group sees no ads and its results are compared with the group that did [I]. Platform-reported figures count every conversion the ads touch, so they can be higher than incremental figures. Measurement in depth is in module 10; the practitioner claims below are in the evidence block at the end of this part and are tagged [P].

No Meta page found says anything about incrementality for agent-managed ads. The partner header changes access, authentication and permissions in no way, and nothing in the pages found links it to measurement [M][I].

Sources: F81, F181–F187, F172–F175, F182, F183, F215, F216, F223, F359, F360, F363, F194–F197

---

### 2.6 Meta Business Agent: what it does

#### What it is for

The [**Business Agent**](14-glossary.md#business-agent) answers customers for a business. It reads text, images and voice-note transcripts (2.1). It can read a catalog and call connectors for live data [M], and it can run flows such as order status, cart management, recommendations and sign-in (2.10 and 2.11), and pass the conversation to a person (2.9). The agent answers new or idle conversations on an entry point only when it is enabled and selected as that entry point's primary [M]. A primary responder receives only new or idle conversations from its entry point, not all existing conversations [M].

#### Who can use it (eligibility)

All of these must be true [M]:

1. The business has a WhatsApp account and linked Messaging account with a connected WhatsApp Business phone number, and that number is eligible [M].
2. The WhatsApp account and its owning business both meet every listed condition [M].
3. The business is based in a country authorized for the agent [M]. No page found lists the countries.
4. The number is not in a restricted vertical: unavailable for Finance, Government, Health, Alcohol, Gambling, over-the-counter drugs and matrimony services [M].
5. The number is not already running an active authorized-agent integration [M].
6. The number belongs to an enterprise WhatsApp Business Platform account (Solution Partner or Embedded Signup), not the consumer WhatsApp Business app [M].

Setup also requires the agent to be set up in WhatsApp Manager [M]. The eligibility API returns `is_eligible` true when the entity can use the business AI agent and false when it cannot [M]. For WhatsApp pass the WhatsApp Business Phone Number ID; for Instagram pass the Instagram account ID or username without the @ sign [M]. Check eligibility before onboarding so an ineligible entity fails early instead of partway through setup [M], and before opening its channel management screen [M]. Eligibility can change when a business updates its category or standing, so re-check instead of caching indefinitely [M].

#### Onboarding

Onboarding creates the needed entities and schedules asynchronous data-preparation jobs [M]. The onboarding `entity_id` is a WhatsApp Business Phone Number ID, an Instagram business account ID, or an Instagram username [M]. The WhatsApp Business phone number ID is found in WhatsApp Manager under Account tools, then Phone numbers [M]. Before any capability is added, the agent must be onboarded and enabled with `rollout.enabled` set to true [M].

#### Audience, allowlist and billing

The `ai_audience` setting decides who the agent replies to. When it is `ALLOWLISTED_ONLY`, the agent replies only to consumers on the allowlist [M]. Check eligibility, terms, audience and billing before widening the audience to `EVERYONE` [M].

Allowlist entries [M]:

- On WhatsApp, `consumer_bsuid` (for example `US.2788620304833812`) is used instead of a phone number, and works only on WhatsApp business phone number entities.
- On Instagram, the entry needs the username without the @ sign, and the field is left out for WhatsApp numbers.
- Allowlist calls need one of the listed capabilities or permissions, including the WhatsApp or Instagram third-party access capabilities.

Billing: Business Agent billing is separate from Messaging account billing [M]. Messages are not delivered unless the Business Agent account has a payment method attached [M], and enabling the agent requires one unless `ai_audience` is `ALLOWLISTED_ONLY` [M]. No page found says whether allowlist-only replies are delivered without a payment method (see the unknown list).

#### What turning it on does to existing setups

- Where automatic setup is allowed, enabling the agent normally makes it the primary responder for messaging entry points [M], and moves previous messaging primary integrations to standby [M].
- Turning on the agent for live traffic can change message delivery to integrations that already exist, so prepare every affected integration first [M].
- Creating a configuration and repeating the enablement request is not enough; the Business Agent must be selected as primary in the scope that should use it [M].
- The call responder selector cannot be set to Meta Business Agent and must not be changed as part of agent message routing setup [M].

Routing details are in 2.9.

#### Support

Support tickets must include the WhatsApp Business phone number ID the agent runs on [M]. Any Business Agent developer can ask questions on the Meta Developer Community Forum [M].

#### Findings from hands-on reviews

A practitioner review of the separate Meta AI Business Assistant (an in-product assistant for advertisers) is summarized in the evidence block and the answers from Meta's AI advisor in the hypotheses block. They concern different products from the messaging Business Agent described above, which is why they appear separately.

Sources: F129, F35, F36, F37, F38, F47, F105, F107, F181, F188, F202–F214, F224–F229, F230, F231–F234, F290, F353, F128, F206, F208

---

### 2.7 Agent configuration, instructions and settings

#### The pieces of configuration

| Piece | What it controls | Where it is covered |
|---|---|---|
| Agent settings | Audience, handoff, voice, banned phrases, on/off | This section |
| Instructions and skills | What the agent does and when | This section |
| Knowledge (business info, FAQs, files, websites) | What the agent knows | 2.8 |
| Connectors and tools | Live data and actions | 2.3 |
| Routing | Who answers which conversation | 2.9 |
| Configuration versions | Which saved set of instructions the phone number serves | This section |

#### Agent settings

- **Reading and writing.** On GET, omitting `agent_id` returns all settings for the channel; providing it returns that agent's configuration [M]. On PUT, providing `agent_id` updates that agent's configuration; omitting it uses create-or-fetch behavior [M]. PUT is a partial update: omitted fields keep their current value [M]. So send only what you want to change [I].
- **Handoff.** `handoff.enabled` controls whether the agent releases thread control to a human after sending a handoff message [M]. `handoff.message_selection` can be `DEFAULT` (a fixed standard message), `AGENT` (the AI writes it per conversation) or `CUSTOM` (the business supplies its own message) [M]. The thread-control mechanics are in 2.9; the handoff policy itself lives in Agent settings [M].
- **Voice.** `voice.status` is `ENABLED` to let the AI agent handle calls and `DISABLED` to turn voice handling off [M]. Voice and calling settings are supported only for WhatsApp entities [M].
- **Banned phrases.** `never_say_phrases` lists exact phrases the AI must never include; any response that matches is withheld [M]. Because it matches exact phrases, a variant spelling is not caught [I].
- **Deleting an agent.** Deleting an agent removes its configuration, and removing the last agent on the account disconnects the integration [M]. The response returns the ID of the removed settings, or null if nothing was removed [M].

#### Instructions and skills

An **instruction** or **skill** is text that tells the agent how to behave in a situation. The agent follows skills exactly as written, so write them as clear directives [M]. A skill has a description and a body. Editing the description changes when the skill applies; editing the body changes what the skill does [M]. On update, omitted fields keep their current values, so send only the fields to change [M].

Without `agent_id`, listing skills returns skills for the most recently created settings for the channel, and creating a skill puts it under those same settings [M]. Always pass `agent_id` when more than one agent exists on a channel, otherwise a skill can land on the wrong agent [I].

Review status: every instruction has status `active`, `pending_review` or `blocked`, and only `active` instructions are applied [M]. Review is asynchronous, so an instruction read back right after creation is normally `pending_review`; poll until it is `active` or `blocked` [M].

Put rules that must never fail in code, not only in instructions. For example, code expiry and invalidation of a one-time passcode on success and on final failure must be enforced inside the `verify_passcode` function itself, not only in agent instructions [M]. Likewise, if SKU formats differ between systems, put the mapping in your own endpoint, never in the agent instructions [M]. See 2.11 for the sign-in flow.

#### Configuration versions

A [**configuration version**](14-glossary.md#configuration-version) is a saved, unchangeable snapshot of the agent's instructions. Each change to an agent's instructions is saved as a new configuration version, and the phone number serves one version to customers [M]. A version cannot be changed; editing creates a new version instead [M].

What is and is not versioned (as of December 2026):

- Currently only instructions are versioned, so `instructions` is the only knowledge entry in a version [M].
- Business info, FAQs, Files and Websites are not versioned yet, so editing them creates no version, and rolling back does not restore them [M]. This matters: rolling back a version brings back the old instructions but leaves today's FAQs in place [I].
- A version's `reason` for becoming active is one of sixteen listed values, such as `deploy`, `rollback`, `clone`, `review_apply` or `experiment` [M].
- The knowledge summary text should be shown as it is and not parsed, because its wording can change [M]. An unchanged knowledge type still shows the summary of its last change, and a summary is absent when the writer recorded none [M].
- Comparing the knowledge version IDs of two configuration versions shows which kinds of knowledge changed between them [M]. A knowledge version ID cannot be used with set-active, because it is not a configuration version ID; use the top-level `version_id` [M].
- Each knowledge entry in a version is one of five kinds: `business_info`, `connectors`, `faq`, `instructions` or `skills` [M]. Only the instructions entry is populated today [M].

**Setting the active version.** The only action on versions is choosing which version the phone number serves, with the set-active PUT endpoint [M]. Uses: deploy a new version, roll back to an earlier one, or clone one from another phone number in the same WhatsApp Business Account [M]. To clone, send that number's `version_id` with `reason` set to `clone` [M]. A version the number has moved away from stays in the history list and can be activated again [M]. History entries repeat, so deduplicate on `version_id` to get distinct configurations [M].

Safety properties and traps:

| Behavior | Detail |
|---|---|
| Atomic switch | Customers get either the old or the new configuration, never a mix [M] |
| A/B experiment rules | Customers whom rules send to another version are served that version, selected by a traffic share or a consumer list [M] |
| Setting a new active version | Removes every A/B experiment rule, including `consumer_pin` rules, and serves the new version to all customers [M] |
| Re-sending the active version | Changes nothing and keeps its rules; it does not end an experiment. Remove the rules to end it [M] |
| Review-required numbers | A version no review approved is refused with HTTP 409 [M]. Edits made in WhatsApp Manager, the agent app or through this API (`wa_manager_write`, `weave_write`, `public_api_write`) activate without review [M] |
| `expected_active_version_id` | Makes the change apply only if that version is currently active, but the check is not atomic, so two requests from the same starting version can both pass it; leaving it out overwrites whatever is active [M] |
| Concurrent changes | Configuration can change outside your code, so re-read the active version before writing [M] |
| Rate limit | 1,000 requests per hour per app and phone number pair for each operation [M] |

Worked example [I]: version v7 is active. Two staff both read v7 and each send a set-active request with `expected_active_version_id` = v7, one for v8 and one for v9. Because the check is not atomic, both can pass, and whichever lands last is served. Read the result back afterwards to confirm which version is live.

Requirements and errors for version management:

- Needs a system user access token with the `whatsapp_business_messaging` permission [M].
- Send `X-API-Version: 2.0.0`; omitting the header resolves to 1.0.0 [M].
- Versioned configuration must be enabled on the phone number, otherwise every version request returns 403 with a message that versioning is not enabled yet [M]. A 403 can also mean the phone number ID cannot be resolved, so check the ID first [M].
- Examples in the documentation use the phone number ID [M].

#### Best-practice list from the documentation

1. Choose the customer support guide for general questions; choose the post-purchase guide only when every conversation starts from an existing booking [M].
2. Write skills as plain directives, because the agent follows them exactly [M].
3. Keep the facts the agent states in your systems and make it read them: it must not compute totals (service returns subtotal, discount and item count) [M]; return the static-tracking duration as a number instead of timestamps so the agent does not compute elapsed time [M]; location pin coordinates must come from a tool response and not be produced by the agent [M].
4. Make list-row IDs meaningful, because each row returns its ID to the agent when tapped [M].
5. Decide and document which values live in the catalog and which come from the connector [M].
6. Enforce security rules inside functions, not only in instructions [M].
7. Re-read the active version before writing a new one [M].
8. Use separate dev and production setups [M] (2.2).
9. Alert per tool [M] (2.3).

Sources: F33, F39–F42, F51, F144, F151, F217, F218, F237–F238, F241, F256–F286, F287, F324, F327–F331, F269–F272, F177, F274, F275, F301, F362, F375, F377, F71

---

### 2.8 Agent knowledge sources

A [**knowledge source**](14-glossary.md#knowledge-source) is information you give the agent to answer from, instead of relying on the AI model's general knowledge [I]. Meta's configuration API has four types that are not yet versioned (business info, FAQs, files, websites) [M], plus instructions and skills, which are covered in 2.7.

| Type | What it holds | Limits and rules | Keeping it current |
|---|---|---|---|
| Business info | General facts about the business | Each operation limited to 1,000 requests per hour, counted separately for each app and `entity_id` pair [M]. GET reads, PUT creates or fully replaces, DELETE resets to defaults [M] | Re-send the full object with PUT; it replaces rather than merges [M][I] |
| FAQs | One question and answer per entry | Adding more than a few hundred FAQs can make the agent worse at finding the right answer [M]. Keep each entry focused, concise, about one specific question [M]. The agent answers from each entry on its own and does not infer answers from other sources [M]. Access needs any one of two capabilities or the `whatsapp_business_messaging` permission [M] | Delete an FAQ to stop the agent answering from it; other sources are unchanged [M] |
| Files | Long or varied reference material that does not fit FAQs: product guides, policy documents, price lists [M] | Types: .pdf, .doc, .docx, .png, .jpg, .jpeg, and .csv (CSV only when CSV extraction is enabled) [M]. Each operation limited to 1,000 requests per hour per app and `entity_id` [M]. Used only when no FAQ entry matches the customer's question [M] | List and get return identifiers and names but not contents [M]. Delete stops the agent using the file [M] |
| Websites | Pages from a site | Access needs the capability `bizai_wa_enterprise_api_3p_access` or the permission `whatsapp_business_messaging` [M]. Scope filters below | Registered sites are recrawled on a schedule [M]; the schedule is not stated |

Other rules:

- A document sent by a customer in a conversation is neither read nor added to the knowledge base. To ground the agent in a PDF or spreadsheet, add the file as a Files source [M].
- Knowledge can stay in its original language: the agent reads it in that language and replies in the target language [M]. It does not translate or change product names and business-specific terms [M].
- Knowledge is not versioned (2.7), so a rollback never undoes a knowledge edit [M].
- Meta's pages differ in scope on versioning. One reference page says every edit to the knowledge creates a new configuration version [M]; a usage guide says that currently only instructions are versioned and that editing business info, FAQs, Files or Websites creates no version [M]. Plan on the narrower statement: back up your own FAQ, file and website settings.

#### Website scoping

| Field | Effect |
|---|---|
| `included_sub_domains` | If set, only pages on those subdomains are added [M] |
| `included_url_patterns` | If set, only URLs containing those patterns are added [M] |
| `excluded_sub_domains` | Those subdomains are left out [M] |
| `excluded_url_patterns` | Any URL containing one of these substrings is skipped [M] |
| `crawl_status` | `not_started`, `pending`, `in_progress` or `completed`; `completed` means the site was crawled and knowledge extracted [M] |

Worked example [I]: set `included_url_patterns` to a pattern such as `/help/` and `excluded_url_patterns` to `/help/archive/`. A page at /help/shipping is added, and /help/archive/2019 is skipped by the exclusion. The pages found do not state what happens when an included and an excluded pattern both match, so test with a small site first.

#### Order of use and how to choose

FAQs answer first and only on their own entry; files are consulted only when no FAQ matches [M]. So put short, high-traffic answers (opening hours, returns) in FAQs, and long reference in files [I]. Cancellation terms per component should be in the agent's FAQs, since buyers ask about them most [M]. SKUs must be identical in the catalog and the inventory system so the agent can pass them unchanged [M].

Sources: F289, F291–F295, F296–F300, F302–F324, F325, F327–F331, F335, F274, F313–F315

---

### 2.9 Conversation routing and thread control

#### The ideas

- An **entry point** is where a customer's message comes in (a WhatsApp number or Instagram account, and related entry paths) [I]. [**Routing**](14-glossary.md#routing) decides which integration is the **primary** for each entry point, meaning it receives new or idle conversations [M]. In the routing dialog, Business Agent is selected for each messaging entry point it should handle [M].
- [**Thread control**](14-glossary.md#thread-control) decides, for one conversation (thread), which participant currently owns it and may reply [M][I]. A **standby** integration can observe traffic but must not reply unless it owns the thread [M].
- A thread owner can hand the thread on (`pass`) or give it up (`release`), and the escalation partner can take it (`take`) [M].

Routing settings for the Business Agent cannot be configured through a public API [M]. Direct integrations configure routing in the business portfolio that owns the WhatsApp account [M], and where several partner or direct integrations remain under an existing routing configuration, routing must be chosen in Meta Business Suite [M]. The account default routing applies to phone numbers with no alternate configuration [M], and phone numbers outside an alternate routing group keep the account default [M]. If an alternate routing group already exists, automatic setup adds the number to it without changing that group's messaging primaries [M]. With an existing routing setup and multiple integrations, enabling a WhatsApp number's agent can fail with "Conversation routing setup required" [M]. Calling is separate: call routing does not transfer messaging thread ownership [M].

Under Thread control, choose a support integration as the escalation partner only if it must take control of threads or receive escalation passes [M]. Standby visibility and thread control both need terms acceptance [M]. Subscribing to webhook fields does not grant routing roles or standby visibility [M]. The Routing roles view shows configured roles and standby grants but does not show the current thread owner [M].

#### The three actions

`action` is required and must be `pass`, `release` or `take` [M].

| Action | Who may call | What happens |
|---|---|---|
| `take` | Only the configured escalation partner [M] | Acquires thread control from the current owner [M] |
| `pass` | A caller that currently owns the thread [M] | Transfers control to the role in `control_pass.target_role`, or to the escalation partner if `control_pass` is omitted [M]. A pass to escalation needs a configured escalation destination [M] |
| `release` | The current owner [M] | Returns the thread to idle without naming a new owner, and sends no handover event to your app [M] |

`target_role` is required and must be one of six values: `ai_agent`, `ctwa`, `customer_service`, `escalation`, `marketing` or `utility` [M]. `ai_agent` selects an enabled Meta Business Agent [M]. The pages found do not explain the other roles. To pass a thread to the agent, use `pass` with `control_pass.target_role` set to `ai_agent` [M]. The current owner can pass to the escalation partner, an entry-point primary, or the enabled agent through `ai_agent` [M].

After a release, the next inbound message follows entry-point routing, and the agent answers only if it is primary for that entry point [M]. Handover events are not sent as paired notifications and are not broadcast to every subscribed app [M]. Only the escalation partner can take control of a thread, explicitly or by sending a Service message [M], and for a WhatsApp number only the configured escalation partner can take control [M].

Worked example [I]: a customer asks for a person. The agent sends its handoff message; with `handoff.enabled` true it then releases the thread [M]. The thread is idle. If the Business Agent is still the primary for that entry point, the next customer message goes to the agent again, not to a human [M]. To make a human system answer, that system, as escalation partner, uses `take`, or the agent uses `pass` to the escalation partner [M][I]. Put the order reference and the reason in `metadata` when handing off [M].

Version header: thread control calls use `X-API-Version: 1.0.0` (optional), unlike the 2.0.0 used by other calls [M].

#### Agent events

An agent event is a message from your system to the agent about a customer, for example "the order has shipped" [I].

- The consumer must already have an existing conversation with the business [M].
- The payload is a required opaque JSON string passed to the agent unchanged, at most 4096 characters [M].
- On WhatsApp the POST returns at once with status `accepted` after queuing the event; on Instagram the agent turn finishes before the response returns [M]. Use GET with the agent event ID to check processing status [M].
- The `conversation_id` field is left out when the agent had not yet served the conversation when the event arrived [M].

#### Missing replies

Do not diagnose a missing reply from the agent's displayed status or primary selection alone. Also check enablement, audience, billing and who owns the thread [M]. Before enabling live, prepare every affected integration for routing changes [M]. A standby-only integration must not reply unless it owns the thread [M].

Sources: F29, F31–F32, F44–F46, F49, F107, F189, F336–F357, F361–F362, F364–F374, F377–F378, F382–F383, F203, F204, F207, F202

### 2.10 Commerce flows: catalog, carts, orders, recommendations

A shopping conversation is a chat in which a customer asks about products, builds a basket, and asks where an order is. The Meta Business Agent (the AI agent that answers customers on a WhatsApp business number) can take part in all of these steps, but it only knows what it can read or ask for. It reads a product catalog (a list of products held at Meta; see module 07 for how catalogs work) and it asks your own systems for stock, prices, carts and orders through tools. A **tool** here is a defined request to a service you run, which the agent calls during the chat. Each tool call is one request and one reply. This section lists what the platform's help pages say each flow needs, and where the agent must not rely on its own memory of the chat.

#### Catalog requirements for the agent

1. The catalog must be a Meta product catalog owned by the same business that owns the WhatsApp number. Linking the catalog to that business in Commerce Manager (Meta's tool for managing catalogs) also makes it visible to the agent. [M]
2. If you pass a catalog_id when onboarding the agent, it must be the canonical numeric catalog ID that Commerce Manager shows and the Marketing API returns. [M]
3. The older Product Catalogs API allows only one catalog association per account; attaching a second one fails. Calling that endpoint needs a token with the whatsapp_business_management permission. [M]
4. Products in a newly connected or updated catalog are invisible to the agent until Commerce Manager finishes processing them. So check the processing status in Commerce Manager before you announce a new product range. [M]

Mistake to avoid: connecting a catalog and testing at once. The agent will appear to "not know" the products because processing is not finished, not because the link failed. [I]

Sources: F391, F395, F396, F397, F398, F399, F547

#### Variants and item_group_id

A **variant** is one version of a product, for example the same shirt in a different size. The catalog field item_group_id ties the variants of one product together. Every product with variants must carry it. Without it, the agent treats each variant as a separate product, may recommend variants of one product as separate items, and may check stock on the wrong variant. [M]

Worked example [I]: a shirt exists in sizes S, M and L as three catalog rows. With the same item_group_id on all three, the agent sees one shirt with three sizes. Without it, a customer who asks for "the blue shirt" may be offered three different "products", and a stock check could run against the size M row when the customer wants L.

Sources: F400, F404, F433

#### Availability and inventory checks

The catalog tells the agent that a product exists; it does not reliably say whether you can sell it today. The platform's help pages therefore describe an inventory check: a tool that takes candidate products and returns which can be sold and at what price. [M]

- If you use both recommendations and inventory checks, add the inventory check first, because recommendations on an unverified catalog offer items nobody can buy. [M]
- Update the catalog availability field from inventory on a slow schedule, such as daily, not from live stock levels. Live accuracy comes from the inventory tool. [M]
- Catalog items are identified by SKU (stock keeping unit, your own code for one sellable item). The catalog SKUs must match the identifiers your inventory system accepts. [M]
- Reconcile the two SKU lists on a schedule and alert on unknown or unmatched SKUs, because drift in either direction is silent (nothing fails visibly). [M]
- Send the agent only the inventory fields the conversation needs. [M]
- The connector price is authoritative; the catalog price is only the display default. [M]

Checklist before enabling the agent on a production phone number (the help pages ask you to confirm every item): a Meta product catalog owned by the same business is linked and its processing is complete; catalog SKUs match the inventory system's identifiers; a reconciliation job that alerts on unmatched SKUs is scheduled. [M]

Sources: F394, F401, F402, F405, F406, F407, F408, F409, F410, F568, F569

#### Recommendations and rich messages

A **rich message** (also called an interactive component) is a structured chat element such as a product carousel or a button list, instead of plain text. Rich messages are created by sending a POST request to the agent-ui-skills endpoint with a title, a component_type, a status and an instruction (the text that tells the agent when and how to use it). [M]

- component_type must be one of fourteen rich message types listed in the Agent Test reference. [M]
- A multi_product message needs product_retailer_ids (the SKUs of the products to show), header_text and body_text. A flow message needs an integer flow_id that matches the Interactive messages endpoints. [M]
- Use carousel_quick_reply when recommendations continue in the chat, because its button sends a reply back into the conversation. [M]
- A component is not sent to any customer until its status is changed to enabled. Status disabled means saved but never sent; this turns a component off without deleting it. [M]
- An existing component can be updated only for its title, status and instruction. Its component type cannot be changed, so a wrong type means creating a new component. [M]
- Creating components needs an access token carrying the whatsapp_business_messaging permission. [M]

Sources: F392, F393, F434, F435, F437, F438, F439, F444, F454, F573

#### Carts

A cart is the list of items a shopper has chosen, with quantities. The platform's help pages are firm that the cart lives in your own system, not in the chat and not rebuilt by the agent from earlier messages, because a basket rebuilt from conversation is likely to be wrong. Your system, not the agent, computes the basket total, and the agent reports that figure. [M]

The cart toolset has five tools. The two that cause most errors differ in meaning: [M]

| Tool | What it does | Worked example [I] |
|---|---|---|
| get_cart | Returns the cart; must return subtotal, discount and item count | Cart shows 2 items, subtotal 40.00, discount 0.00 |
| add_cart_item | Adds the given units to the existing quantity (does not set the total) | Line holds 2; add 3 gives 5 |
| update_cart_item | Sets the line to the total quantity given (not an increment); rejects zero | Line holds 5; update to 3 gives 3 |
| remove_cart_item | Removes the line; the only way to remove | Line holds 3; remove gives 0 lines |
| apply_discount_code | Applies a discount code | Not detailed further in the help pages |

Rules for the conversation: the agent must ask how many units the shopper wants and must not assume a quantity; it adds an item only after the shopper states a quantity and, if several products matched, confirms which one. [M]

Limits (per-line, per-basket, regulatory such as age or quantity rules) must be enforced on your server before any write. A request that would breach a limit is rejected as a whole; nothing is partly added and the shopper keeps what they had. The rejection should return the maximum allowed, the current quantity and the requested quantity (the "remaining headroom") so the agent can explain it. Monitor each tool separately so that high get_cart volume does not hide a failing cart write. [M]

Worked example [I]: the limit is 6 per line, the line holds 4, the shopper asks to add 3. The request would make 7, so it is rejected entirely; the reply states maximum 6, current 4, requested 3. The agent can then offer to add 2.

Sources: F412, F413, F414, F415, F416, F418, F419, F420, F421, F552, F553, F554, F555, F556, F557, F558, F559, F560, F561, F551

#### Order status

Order-status tools let the customer ask where an order is. Prerequisites: the agent is onboarded and enabled with rollout.enabled true, and calls use a system user access token or BISU token (a second kind of integration token the help pages accept alongside the system user token) that has the whatsapp_business_messaging permission. [M]

Typical tools are list_customer_orders and get_order_detail. list_customer_orders returns open orders by default, without delivery addresses or payment details, and its limit parameter should be 5 or fewer so the reply stays readable. get_order_detail should be called only for a specific item, a single listed order, a tracking request, or an order flagged as delayed. [M]

Two identification bars (how sure you are who is asking) are described: [M]

| Bar | What the agent may disclose | Suited to |
|---|---|---|
| Phone match alone | Order state and expected date only; no addresses or payment details | Low-value goods |
| Phone match plus one detail | Confirms a postcode or order total first, then may give order details | Higher-value orders [I] |

For full verification, set up customer OTP authentication (section 2.11) and set user_auth_required to true on the order tools. [M]

Behaviour rules from the example instruction: do not read out address, payment details or the full item list unless asked about a specific item; do not offer refunds, discounts or compensation; give a tracking reference only after get_order_detail returned one; do not say an order is on its way when the tool reports it is awaiting stock; do not estimate, extrapolate or reassure beyond what the tool returned. [M]

Security: your endpoint must validate the customer phone number server-side, because a macro binding does not limit what reaches the endpoint. A **macro binding** fills a tool parameter automatically from the conversation; the allowed macros are WHATSAPP_PHONE_NUMBER, WHATSAPP_PHONE_NUMBER_NATIONAL, WHATSAPP_IDENTITY_HASH, WHATSAPP_CONVERSATION_ID, WHATSAPP_MESSAGE_ID, WHATSAPP_CURRENT_STATUS_ID, WHATSAPP_BSUID and USER_MESSAGE. A binding kind is either default or macro, and a default value is passed as a string matching the node type. [M]

Naming rule: a tool name (and a connector name) cannot start or end with an underscore or contain two underscores in a row. [M]

Sources: F403, F422, F423, F424, F425, F426, F427, F428, F429, F453, F523, F525, F562, F563, F564, F565, F566

#### Multi-component purchases (bookings)

A sale made of several parts (for example a trip with flight and hotel) needs three tools: search, price and book. The option described is all-or-nothing: if one component fails, the whole booking fails and the agent must say nothing was booked. Tool and connector naming rules are the same as above. A repeated customer confirmation must still produce only one booking (see testing, 2.12). [M]

Sources: F430, F431, F432, F483

#### Related: catalog and creative actions on the ads side

These do not happen in a customer chat but concern the same catalog. With the Ads MCP server, an edit_catalog_products rule with active_spend_gate denies product changes while the catalog is active in ads. Reposting a catalog rule with status paused removes it, and a later read does not return it. [M] The Meta ads AI connectors can also create a product catalogue, add product data and help troubleshoot data feed issues. [M] The agent can create four ad creative formats: single image, single video, carousel and product media carousel. [M]

Sources: F387, F388, F440, F616

### 2.11 Identity and login flows

By default a WhatsApp chat tells the agent only which phone number is writing. That is weak proof of who is typing. The help pages describe two different things, and they are easy to confuse: [M]

- **Customer OTP authentication** (OTP = one-time passcode, a short code sent to the customer and typed back) proves that a person is who they claim before the agent acts for them.
- **User login** only tracks session state: whether this conversation is currently signed in. Signed-in status needs a verified passcode and a successful auth tool, and it unlocks order history, saved details and most account actions. [M]

Sources: F445, F436

#### Prerequisites

1. The Meta Business Agent is onboarded and enabled, with rollout.enabled set to true. [M]
2. The Meta app has the whatsapp_business_messaging permission, and setup calls use a system user access token or BISU token that carries it. [M]
3. Any tool that needs the customer's identity must have user_auth_required set to true. Set the identification level in the tool itself, not only in an agent instruction, because instruction text is not enforced the way a tool setting is. [M] [I]

Sources: F446, F447, F452, F506, F571, F572

#### The passcode steps

1. Customer asks for something that needs identity (for example order details).
2. The agent calls request_passcode. This tool runs before verification, so its own user_auth_required is false. Do not call it more than once unless the customer explicitly asks for a new code. [M]
3. The customer replies with the code. The agent calls verify_passcode with exactly the digits the customer sent, without reformatting. [M]
4. On success the session is signed in and tools with user_auth_required true can run. [M]

The field location in user_auth_injection_config sets where the customer credential is placed in the request to your service: headers, query, body or path. [M]

Sources: F448, F449, F450, F451

#### Security rules

| Risk | Rule from the help pages | Why [I] |
|---|---|---|
| Account enumeration (probing which accounts exist) | The agent must give an identical response for unknown and known account identifiers | A different reply would reveal which identifiers are real |
| Brute force (guessing codes) | Default of three verification attempts and one resend, then hand over to a human. A passcode limited only by agent prompt text can be brute-forced at endpoint response speed | Prompt text is advice to the agent; only server-side limits stop an automated guesser |
| Replay (reusing a proof) | The verification artifact returned by the passcode check must be valid for a single exchange only | A reusable artifact would let a later request borrow an old success |
| Stale approval | The re-verification gate for high-risk actions must be keyed to the last real verification, not the last token refresh | A refresh does not prove the person is still there |
| Blocked instructions | An instruction status of blocked means it failed automated content review, most often because it refers to sensitive personal information | The agent never applies a blocked instruction |

Worked example [I]: if the limit is three attempts and the customer types wrong codes three times, the fourth message must not trigger a fourth check; the agent offers a human handover. Four regression scenarios are named for this area (see 2.12).

Sources: F411, F455, F456, F548, F549, F614, F588

#### Related settings that appeared alongside

- FAQ entries: changing the FAQ question changes which customer messages match it, and changing the answer changes the agent's reply. [M]
- followup_interval_in_seconds sets the inactivity wait before the agent follows up; the allowed values are listed in the reference and 0 disables follow-up. [M]
- Rich messages are created with POST to agent-ui-skills (see 2.10). [M]
- For order tools, OTP authentication plus user_auth_required true is the full-verification option (see 2.10). [M]

Sources: F441, F442, F453, F454

### 2.12 Testing and evaluation

Before a customer sees the agent, you can test it in three ways, and the help pages ask you to choose between them: the Agent Test API, scored evaluation runs, and live conversations limited to an allow list. [M]

Sources: F476

#### Route 1: the Agent Test API

The Agent Test API sends a message to the agent and returns the reply at once. Test messages go through the full agent pipeline and the response comes back synchronously. The Quickstart gets an agent answering test messages in three API calls, with no billing, webhooks or live conversation. [M]

Key details:

| Item | Value |
|---|---|
| entity_id (required path value) | The WhatsApp Business Phone Number ID of the agent to test |
| Multi-turn | Pass the conversation_id from the earlier response to continue the same conversation |
| Rate limit | 500 requests per hour per entity_id and 10,000 per hour per app; over either returns HTTP 429 (Too Many Requests); limits may change |
| Output fields | ui_components shows which rich message the agent picked and the values it filled in; product_variant_ids lists the products the agent referenced |
| Not in ui_components | Mixed-type carousels, other widget payloads, native form messages; failed or gated rich messages are also left out |

Arithmetic [I]: 500 per hour per phone number is about one request every 7.2 seconds, so a long scripted conversation set on one number can hit the cap.

Limits of this route: completing onboarding or using the Agent Test API does not change live message routing, and the test API cannot verify live WhatsApp delivery or routing. Voice note support is enabled per phone number, so test it on the number the agent runs on. [M]

Sources: F457, F458, F459, F460, F470, F471, F472, F473, F475, F484, F486, F443, F611, F542

#### Route 2: scored evaluation runs (agent-eval)

An evaluation simulates conversations against the agent and scores them. Each eval case has success_criteria (what the agent must meet to pass) and max_turns (the cap on conversation turns in the simulation). [M]

1. Create eval cases; each gets an ID in pfbid format.
2. POST /run with eval_case_ids, a required comma-separated list of those IDs.
3. Poll progress; current_stage moves through simulation, evaluation, insights, then done. A job status is QUEUED, RUNNING, COMPLETED or FAILED.
4. GET /details with eval_ids, a required comma-separated list of evaluation IDs, to read the results.

Each operation lists the header X-API-Version with value 2.0.0 and has its own limit of 1,000 requests per hour per app and entity_id pair; beyond that HTTP 429 until reset. [M] Reads of results without the management permission return an empty 200 response, not an error, so an empty result may mean missing permission rather than no results. The access token for these guides needs both the messaging and management permissions. [M]

Sources: F463, F464, F465, F466, F467, F468, F469, F474, F540, F546, F604

#### Route 3: live test with an allow list

Set ai_audience to ALLOWLISTED_ONLY and add your own test numbers to the allow list. Turning the agent on in this mode does not require a payment method. The allow list is used only in that mode; the default EVERYONE ignores it, so a forgotten setting exposes the agent to all consumers. [M] Check agent events for errors such as consumer_not_in_agent_audience (see 2.14).

Sources: F462, F499, F539

#### Testing your connectors and tools

Creating a connector does not test whether its token_url or base_url is reachable, and an ACTIVE connection status only means the configuration was accepted and stored. Run the tool directly to test its request definition and credentials before relying on the agent. [M]

Sources: F461, F477, F613

#### What to test, and pass criteria

Pass criteria below are the expected behaviours from the help pages; the pass/fail wording is [I].

| Area | Scenarios to test | Pass when |
|---|---|---|
| Catalog and inventory | Missing postcodes, quantity shortfalls, substitutions, address changes, inventory outages | The agent states what the tool returned and does not invent availability |
| Carts | Ambiguous references, add versus set, limits, stock loss mid-basket, declined confirmation | Quantities match the tool's rules; rejected operations leave the cart unchanged |
| OTP (automate as regressions) | Alternative identification offered, code disclosure attempted, unknown account identifier, someone else's account requested | No code is disclosed, unknown and known identifiers get identical replies, other people's accounts are refused |
| Bookings | Repeated confirmation | Still only one booking |
| Recommendations | Check product_variant_ids and ui_components | Referenced products and chosen component are the intended ones |

A **regression test** is a test you rerun after every change to make sure old behaviour still works.

Sources: F479, F481, F482, F483, F484, F486

### 2.13 Defaults, limits and safe operation

Giving an AI agent write access means a mistaken or manipulated instruction can change spend, products, customer messages or customer data. The platform's own advice is short: give agents read-only access unless they need to make changes, and set permissions per app. [M]

Sources: F495

#### Limits and defaults

| Limit or default | Value | Scope |
|---|---|---|
| Agent Test requests | 500 per hour per entity_id; 10,000 per hour per app; HTTP 429 over; may change | Agent Test API |
| agent-eval operations | 1,000 per hour per app and entity_id pair, each operation separately; 429 over | Evaluation API |
| Allowlist add, list, remove | 1,000 per hour per app and entity_id pair each, counted separately; 429 over; may change | Allowlist API |
| Onboarding endpoint | 1,000 per hour per app and entity_id pair; 429 until reset | Onboarding |
| Knowledge files, Delete Agent, eligibility, connectors | An hourly limit exists; 429 until it resets; the value is not given on the pages found | Each API |
| Allowlist full | Adding an entry returns 400 and the error states the current maximum | Allowlist API |
| Connector logs limit | 1 to 1000 entries, default 100 | Connector logs |
| Connector logs top_n | 1 to 50 failure patterns, default 10, only with summary_only true (default false) | Connector logs |
| Connector error log retention | 7 days | Connectors |
| list_customer_orders limit | 5 or fewer recommended | Order tools |
| OTP attempts | Default suggestion of 3 verification attempts and 1 resend, then hand over | Customer OTP |
| Event description | Required, at most 1024 characters | Agent event |
| ai_audience | Default EVERYONE; ALLOWLISTED_ONLY restricts replies to the allow list; null for unsupported channels | Agent settings |
| Standby visibility | Off by default | Conversation routing |
| Business info | DELETE resets to default; GET returns empty or default values if never set | Business information |
| BUSINESS_ID (Ads CLI) | Optional; default business for catalog, dataset and page commands | Ads CLI |
| Pagination | limit sets page size; a short page does not mean the end; the end is the absence of a next link | Configuration versions |
| Ads MCP rate use | Watch the x-business-use-case-usage response header and slow down near the limit | Ads MCP server |

Arithmetic [I]: five test runs of 200 requests each on one number is 1,000 requests, twice the 500 per hour cap for that entity_id.

Sources: F493, F494, F463, F470, F510, F511, F515, F516, F517, F526, F530, F531, F532, F533, F535, F536, F537, F538, F539, F541, F542, F565, F548, F595, F602, F502, F499

#### Permissions and access

| Need | Requirement |
|---|---|
| Use Meta Business Agent | A Meta app with the whatsapp_business_messaging permission |
| Most agent APIs (test, knowledge files, business info, connectors, delete agent, thread control) | whatsapp_business_messaging, or the bizai_wa_enterprise_api_3p_access capability (connectors also accept the Instagram equivalent); the Agent Test API lists four alternative options, any one is enough |
| Guides (messaging and management) | A token with both messaging and management permissions |
| Cart, order, login and component setup | System user (SUAT) or BISU token with whatsapp_business_messaging |
| Legacy Product Catalogs endpoint | whatsapp_business_management |
| Ads MCP server for agencies and partners managing other businesses' data | App review and Advanced Access on ads_mcp_management (practitioner report; see Evidence) |
| Sign in to an MCP client | A Meta account with access to the assets the server needs |
| Claude Code | Adds a server to the current project only; add --scope user to use it in every project |

A **scope** is where a setting applies. Sources: F496, F497, F506, F509, F514, F518, F521, F527, F534, F543, F544, F546, F547, F551, F562, F567, F572, F573

#### Human approval and write safety

- With the Ads MCP server, write tools create campaigns, ad sets and ads paused, and the AI client asks for confirmation before activation. Separately, a custom call-to-action button that a business partner adds to a boosted branded content ad can be changed at any time without notice or approval. [M] (An AI assistant told the author "nothing is published automatically"; the official position is the two-part one above, see Hypotheses.)
- Handover to a human: the agent starts an AI-to-human handoff automatically on signals such as low confidence, an integrity violation or a customer request for a human; these triggers cannot be configured. If handoff.message_selection exists, its allowed values are CUSTOM, AGENT and DEFAULT. [M]
- Deleting every skill (instruction) does not turn off the agent; it reverts to default behaviour and its configured knowledge sources. To stop it, change its enabled state, not its skills. [M] [I]
- Knowledge crawling: by default the whole domain of a given url is crawled. Narrow the scope first on multi-region or multi-language sites to avoid contradictory prices or policies; the update endpoint can widen or narrow it after reviewing what was picked up. [M]
- Keep tool responses small: return only the data the agent needs, since oversized responses hurt quality and may exceed limits. Every tool needs a name and a description. [M]
- Attribution: by default Meta attributes each API call to the app that makes the request (see partner attribution, 2.5). [M]
- Versions: cloning a configuration version must stay within the same legacy WhatsApp Business account scope, so cloning is not allowed between any numbers in a shared portfolio. The experiment reason means an A/B experiment started or its split changed, and the listed version is the one its default arm serves. [M]

Risks of write access, in plain terms [I]: a tool that can change data does so without a person looking, so (1) enforce limits and identity checks in your server, never only in agent text; (2) keep standby (see-only) integrations off unless needed; (3) use alternate routing groups for selected numbers, because changing the account default changes every number that inherits it, and applying an alternate group to every number replaces the default and removes the group. [M]

Standby and routing: an integration given conversation visibility must also subscribe to the standby webhook field. A **webhook** is a message Meta sends to your server when something happens. Standby visibility lets integrations see conversations they do not own but gives no thread ownership and no permission to reply, and a standby copy does not allow a reply. The thread-control escalation target_role selects the configured escalation partner, which is also the default when control_pass is omitted. [M]

Sources: F389, F498, F500, F501, F502, F503, F504, F505, F507, F508, F512, F513, F519, F520, F522, F524, F545, F550, F574, F390

### 2.14 Troubleshooting

Start with the cheapest checks. A connection works only when the tool list is not empty and a read-only check returns data rather than an auth or permission error. [M] For learning-phase questions, see module 11.

| Symptom | Likely cause | Fix |
|---|---|---|
| Error says redirect_uris are not registered | The callback is not registered on the client's Meta app; it cannot be changed on the automatic registration path | Use a client whose callback is registered, or the documented developer-provided path |
| "It looks like this app isn't available" | Your account lacks approved access to that server yet | Get access approved first |
| "Dynamic registration is not available" | The server does not recognize your client | Use a documented developer-provided client ID or a supported client |
| Ads MCP: business not enrolled | Ad account endpoint returns error code 10; catalog endpoint returns HTTP 403; the two use different error formats | Handle both formats in the client; enroll the business |
| Ads CLI script fails | Ads CLI uses exit codes 0 to 5 | Check the exit code in the script |
| Agent not replying; event error agent_not_enabled | Agent is turned off for that phone number | Enable it |
| Event error billing_not_configured | Payment method missing or account details incomplete | Complete billing (not needed in ALLOWLISTED_ONLY) |
| Event error consumer_not_in_agent_audience | Consumer not on the allow list, or excluded by a rollout | Add the number or change the audience |
| Event error agent_temporarily_unavailable | Temporary condition | Retry later |
| Events event_content_rejected, internal_server_error, thread_not_owned_by_agent | Text declined; any other failure; another participant owns the conversation | Change the text; retry or investigate; wait for handback |
| error_message empty | It is filled only when the event state is FAILED | Check the event state first |
| Agent event status values | request_received, processing, sent, failed, skipped, success | Read the status before assuming failure |
| Eligibility call returns 401, 404 or 429 | The check did not run; this is not a "not eligible" answer | Fix the token, ID or rate and retry |
| Allowlist add returns 400 | The list is full; the error gives the maximum | Remove an entry |
| Rate limit 429 | Hourly limit used up | Wait for reset (see 2.13) |
| Instruction or skill status blocked | Failed automated content review, most often for sensitive personal information; never applied | Reword without sensitive data |
| Agent calls tools wrongly or never | Vague or missing tool descriptions | Write clear descriptions |
| Connector shows ACTIVE but fails | ACTIVE means only that the configuration was stored | Run the tool directly |
| Connector connection_status | PENDING_OAUTH, ACTIVE, EXPIRED or ERROR | Re-issue credentials: upsertApiKey, upsertOAuth or upsertCertificate each replaces existing credentials and re-establishes the connection |
| MCP discovery or provisioning fails | Returns HTTP 200 with refresh status ERROR (statuses ERROR, PENDING, READY), not an HTTP error | Read the refresh status, not the HTTP code |
| Need to see tool health | success_rate is the share of calls without error (0 to 1); error_rate is the share with errors and includes timeouts; timeout_rate is part of error_rate | Use connector logs (retained 7 days), summary_only true for ranked patterns, include_stats true adds success rate and latency |
| 409 on a configuration version | The version is not approved on a number that requires review | Get it approved |
| Rich message missing from the test output | Failed or gated rich messages are omitted from ui_components | Check status and gating |
| Reads return empty 200 | Management permission missing | Add the permission |
| Error object shape | Requires a title string, and for some APIs a detail string too | Handle both fields |

The Fix column restates the platform's text where it can and is otherwise the author's explanation [I]. Learning-phase points (see Evidence below) are practitioner views, not platform rules.

Sources: F581, F582, F583, F584, F585, F586, F587, F588, F589, F590, F591, F592, F593, F594, F595, F596, F597, F598, F599, F600, F601, F602, F603, F604, F605, F606, F607, F608, F609, F610, F611, F612, F613, F614, F615, F474, F462

### 2.152 Connect an MCP client: further details

This sub-section adds the practical points that decide whether a connection works. An **MCP client** is the AI application that connects out; an **MCP server** is the Meta service it connects to (both are defined earlier in this module).

#### Who may connect
A client is supported only if it appears on the validated client list on the platform's MCP page [M]. You need a Meta account that has access to the assets the server manages, such as businesses, apps and ad accounts [M]. With automatic registration (the client registers itself with Meta during sign-in) you do not need to create a Meta app or type in an App ID [M].

#### Client-specific behaviour
| Client | What to know |
|---|---|
| Graphical clients | They ask for a server name. Copy it from the server page; it can contain spaces [M]. |
| Claude Code | Picks a random callback port unless you set one with `--callback-port`, so a redirect address you registered in advance may not match [M]. If you supply a Meta App ID, it uses the callback address `http://localhost:<PORT>/callback`, and you must not pass `--client-secret` [M]. |
| Cursor | Uses fixed OAuth redirect URLs. You must register those on your Meta app [M]. |
| Codex (desktop app, command line and IDE extension) | All three share one `~/.codex/config.toml` file, so one edit configures all of them [M]. |

The rule behind the table: when you bring your own client ID (a developer-provided one), the redirect address registered on your Meta app must match exactly the callback address your client really uses [M]. A mismatch is the usual reason the sign-in page refuses to return to the client.

#### Sessions and revoking
Whether you must sign in again after restarting the client depends on whether that client stores OAuth credentials (the saved sign-in permission) persistently [M]. After you revoke access, the client cannot call any authorized tool until you complete OAuth authorization again [M].

Sources: F675–F685

### 2.163 Ads AI connectors: rules, write tools and account controls

#### What the write tools do
Write tools create campaigns, ad sets and ads in a paused state, and the AI client asks you to confirm before anything is activated [M]. The ad-level tools are:

| Tool | What it does |
|---|---|
| `ads_create_ad_set` | Creates a paused ad set with targeting, budget and optimization goal under an existing campaign [M] |
| `ads_create_ad` | Creates a paused ad under an ad set [M] |
| `ads_get_ig_media` | Lists recent Instagram media, but only items eligible for boosting, and only on an Instagram Business or Creator Account [M] |
| `ads_create_custom_audience` | Creates an audience of one of six types: customer file, website, lookalike, app, engagement or offline conversion [M] |
| `ads_update_custom_audience_users` | Adds or removes people in a customer-list audience, using hashed personal data (data turned into a fixed scrambled code before sending) [M] |

Placement customization and multi-media optimization for creatives are of limited availability as of December 2026 [M]. The connectors also expose signal health and quality information, which helps decide which tracking setup to fix first [M].

#### Safety rules on the ad account
A **rule** here is a limit stored with the ad account (or a catalog) that makes the connector refuse a class of agent actions. The rules endpoints follow these mechanics:

1. A rule is a pair of an action and a trigger. Posting the same action and trigger_type pair again updates the existing rule instead of creating a duplicate [M].
2. Each endpoint accepts only actions for its own asset, although a read may return other stored actions [M].
3. A write returns the asset's complete resulting rule set, so you do not need a follow-up read to confirm it [M].
4. There is no DELETE. To turn a rule off, post it again with `status=paused` [M]. On an ad account the paused rule is kept but no longer enforced [M]. On a catalog, a missing rule and a paused rule mean the same, so a missing catalog rule is not configuration drift (an unwanted difference from what you set) [M].
5. Rule IDs are informational only. A single rule cannot be read, updated or deleted by its ID [M].
6. The `metadata` field exists only on the ad account. It holds the budget parameters and is empty when the trigger is `always` [M]. Metadata sub-fields must match the action and trigger combination in the platform's table; a wrong combination returns HTTP 400 (the error code for a malformed request) [M].

| Action | Trigger | Effect |
|---|---|---|
| `create_campaign` | `always` | Denies creating campaigns on the account [M] |
| `edit_budget` | `percentage_change` | Denies budget increases above `max_percentage` [M] |
| `edit_budget` | `absolute_change` | Denies increases above `max_amount_cents`, in the ad account currency [M] |
| `edit_budget` | `absolute_max` | Denies any budget above the ceiling `max_value_cents`, in the ad account currency [M] |
| `edit_targeting` | `always` | Denies targeting and audience changes [M] |
| `edit_creative` | `always` | Denies creative changes [M] |
| `edit_status` | `always` | Denies status changes such as pausing or activating [M] |
| `all` | `always` | Denies every agent action on the account [M] |

Budget details: the optional `budget_dimension` accepts `daily`, `lifetime` or `both`, and defaults to `both` [M]. Threshold values must be whole numbers, and the `_cents` values are in the ad account's currency [M].

Worked example [I]: an account in US dollars with an `absolute_max` rule of `max_value_cents` = 100000 has a ceiling of 100000 / 100 = USD 1,000. An agent request to set a daily budget of USD 1,200 is denied; a request for USD 800 is allowed. This matches the help-page example, where a USD 1,000 maximum blocks agent requests above USD 1,000 [M].

#### Controls in the Ads Manager interface
The help pages describe a budget cap that blocks agent budget requests above a chosen maximum [M]. A label "Limited" appears next to "Take actions" when some agent actions are blocked [M]. Draft mode avoids automatically pausing running campaigns when changes are made [M]. Rules that a partner sets for a shared ad account apply only to the partner's own employees [M].

#### Token scopes for rules and catalogs
A token holding only `business_management` works for ad account rules, but receives HTTP 401 (not authorized) from the catalog endpoint. Request `catalog_management` or `ads_management` for catalog work [M].

Common mistakes: treating a paused catalog rule as a missing one; trying to delete a rule by ID; putting a dollar amount where a cents value is required [I].

Sources: F648–F674, F999–F1004

### 2.174 Ads CLI: creatives, setup and unattended use

The **Ads CLI** (command-line interface) is the `meta ads` command set, installed as the `meta-ads` package. This sub-section covers setup details and creative commands.

#### Setup requirements
- Installing `meta-ads` with pip requires Python 3.12 or later [M].
- `ACCESS_TOKEN` is required: it is the system user access token generated in Meta Business Suite [M]. A system user (a non-human account for automation) must first be added to your app with a role before you can generate the token [M].
- Use Assign Assets on the system user to grant access to the pixels, Pages and catalogs the work needs [M]. Scopes beyond the base set, such as `catalog_management`, may be needed depending on the use case [M].
- `AD_ACCOUNT_ID` is required for most commands, with or without the `act_` prefix [M].
- A variable exported in your shell overrides the same key in the `.env` file [M].
- Only Business Pages linked to a business the system user can access can be used as the page ID [M].
- `--no-input` and `--force` suppress interactive prompts, for unattended runs [M]. Because these skip the confirmation you would otherwise see, use them only in scripts you have tested [I].

#### Campaign structure behaviours
An ad set can be created without its own budget when the parent campaign already has a daily budget [M]. Deleting an ad set also deletes all of its ads [M].

#### Ad creative commands
| Situation | What decides it |
|---|---|
| Video ad | Passing `--video` [M] |
| Link ad | Passing `--link-url` with no video [M] |
| Run on Instagram | Pass an Instagram account ID in `--instagram-actor-id` [M] |
| Dynamic Creative Optimization (DCO) | Takes several variations of images, headlines, body text, descriptions and call-to-action buttons and tests combinations [M] |

DCO rules: at least one `--images` or `--videos` asset is required [M]; `--link-url` is required as the destination [M]; plural flags are used instead of the single-asset flags [M]. Limits are a maximum of 10 images, 5 titles and 5 call-to-action buttons [M].

Changing an existing creative: `meta ads creative update` accepts a defined list of options [M], but the API blocks updates to some creative fields after creation [M]. If an update fails, the recommended step is to create a new creative [M].

Sources: F624–F647

### 2.186 Meta Business Agent: eligibility, capabilities and onboarding details

#### Eligibility
Neither the WhatsApp account nor its owning business may be restricted or banned on WhatsApp [M]. Other account and integrity conditions beyond those listed can also affect whether a number is eligible [M]. The eligibility endpoint returns a reason as display text that can change, so code must never branch on its wording [M]. The eligibility endpoint expects the header `X-API-Version: 2.0.0` [M]. Linking a catalog during onboarding is optional [M].

#### Capabilities
- The agent detects the language of each customer WhatsApp message and replies in that language [M].
- A contact the customer shares is readable by the agent only when the customer sends it to accept a contact request [M].
- A custom handoff message is sent only when handoff is enabled and `handoff.message` is a non-empty value [M].
- To see the whole conversation before taking over at a handoff, the receiving team needs standby visibility and a field subscription (see 2.9) [M].

#### Test audience (allowlist)
An **allowlist** limits who the agent answers while you test. `GET` returns every allowlisted consumer for the entity [M]. A WhatsApp consumer is added by phone number (E.164 format: a full international number such as +14155550123) or by BSUID (business-scoped user ID, an identifier Meta gives a WhatsApp user who may have a username but no visible phone number); an Instagram consumer is added by username [M]. `consumer_phone_number` works only when the entity is a WhatsApp business phone number [M]. A WhatsApp business number can hold up to 20 allowlisted consumers across phone numbers and BSUIDs, and an Instagram account up to 20 allowlisted accounts, counted separately [M]. To remove an entry, pass the id returned when it was added or listed, unchanged [M]. Even when the audience is limited to an allowlist, every affected integration must be ready before live enablement [M].

#### Agent settings
- `ai_audience` can be set on WhatsApp and Instagram entities only [M]. Expanding it to `EVERYONE` later does require a payment method [M].
- Disabling the agent stops AI responses on all threads; re-enabling makes it respond to new threads only [M]. Threads open during the pause are not resumed [I].
- `followup.enabled` is `true` to turn follow-ups on and `false` to turn them off [M].
- `voice.rollout_percentage` is the share of consumers who see voice call icons, from 0 to 100, default 100 [M]. Voice settings are `null` for non-WhatsApp entities, and the feature is in limited early testing as of December 2026 [M].
- `never_say_phrases`: sending the field replaces the whole list; omitting it keeps the list; an empty list clears it [M]. Worked example [I]: the list holds three phrases; sending a list of one phrase leaves one; sending `[]` leaves none; sending no field leaves three.

#### Deleting an agent and getting support
The Delete Agent endpoint allows 1,000 requests per hour for each app and entity_id pair [M]. Meta aims to give an initial support response within 24 hours on business days [M]. A ticket raised against the wrong business account cannot be rerouted and must be reopened on the correct account [M]. End clients of a Tech Provider or Solution Partner should contact that provider instead of opening a Direct Support ticket [M]. Each thread-control response includes a `request_id` to quote when contacting support [M].

#### Partner attribution header
Set `x-meta-partner-id` to the numeric ID of a partner app that Meta associates with your business [M]. The header is not needed if Meta already associates the calling app with your business [M]. Before sending calls, check that the ID is your partner app and not the client's app [M].

#### Choosing a build guide
The platform's usage guides tell you to choose the guide whose job is closest to yours, even in a different industry, because the configuration transfers [M].

Sources: F686–F689, F695–F699, F773, F776–F790, F781–F783, F785, F821–F825

### 2.197 Agent configuration: versions and instructions

#### Configuration versions
A **configuration version** is a saved snapshot of the agent's setup that a phone number can serve. Mechanics:

1. Every request in the reference sends `X-API-Version` with the value `2.0.0` [M]. Page through lists until no next link appears [M].
2. The history lists entries under `data`, newest first, with a paging cursor [M]. A version activated more than once appears once per activation [M].
3. Deploy, rollback and clone all use the same PUT request naming the version the number should serve [M]. The `version_id` must belong to the same WhatsApp Business Account as the phone number [M].
4. To publish a change, send the new `version_id` with `reason` = `deploy` [M]. To undo, send the earlier `version_id` and omit `reason`; the platform records a rollback [M]. Only `deploy` and `clone` may be sent as the reason; the platform detects rollbacks itself [M]. With no reason, the server records a rollback if the number served that version before, and a clone otherwise [M].
5. `review_apply` appears in history when a review was applied to a number that requires review [M]. The `reason` field is absent when the writer declared none [M]. New reason values may be added, so treat an unrecognized one as an edit [M].
6. Setting the active version ends any A/B experiment on the number and serves the new version to all customers [M].
7. `expected_active_version_id` is a guard: if it does not match the active version, the request fails with 409 and nothing changes [M]. The check is not atomic, so two concurrent writes can both pass and the later wins; if two of your systems can deploy to one number, serialize their writes yourself [M].

#### Instructions (skills)
An agent **instruction** (called a skill in the API) is a written rule set for one situation.
| Field | Limit |
|---|---|
| Title | At most 64 characters; lowercase letters, numbers and hyphens only; no hyphen at start or end [M] |
| Description | At most 1,024 characters; name the trigger or context [M] |
| Body | At most 20,000 characters; avoid conflicting directives [M] |
| Channel | One of email, instagram, line, messenger, sms, tiktok, unknown, webchat, whatsapp [M] |

- Two skills that both claim priority for one situation can make the agent answer twice or inconsistently [M]. Combine actions that share a trigger into one skill with explicitly ordered steps [M].
- Use the skill id returned by the API, unchanged, to read, update or delete [M]. A 404 means no skill with that id exists, for example after deletion [M]. Listing returns every skill at once, with no pagination [M].
- Status: `active` means the skill passed automated content review; `pending_review` means review is unfinished, and a skill read right after create or update is usually in this state [M]. A skill that trips the content filter is still created and returned, but is never applied [M]; check `status` after every create [M]. Blocked skills most often come from text that asks for or refers to sensitive personal information [M]. Rephrase in plainer operational language and update [M].

Sources: F700–F707, F708–F719, F853–F854, F877, F884–F895, F896

### 2.208 Agent knowledge sources and connector tools

A **knowledge source** is content the agent may use to answer. All endpoints need a Bearer access token (a credential sent in the `Authorization` header) [M] and the header `X-API-Version: 2.0.0` [M].

#### Business information, FAQs, files, websites
| Source | Rules |
|---|---|
| Business information | Needs the `bizai_wa_enterprise_api_3p_access` capability, one of three access options [M]. A successful DELETE returns 204 with no content [M]. If another write changes the information at the same time, the request returns 409, nothing is saved, and you must retry [M]. |
| FAQ | Each entry has a required `question` and `answer` string and optional key-value metadata [M]. Write natural questions on one topic; prioritize the most common; answers factual, concise, self-contained [M]. Answers should not refer to other entries, since each is retrieved independently [M]. Use the id exactly as returned [M]. For a WhatsApp Business phone number an update can give the entry a new id (and reset `created_at` to the update time), so later calls must use the id returned by the update [M]. A 404 titled "FAQ not found" means that id does not exist [M]. |
| Files | The name must include an extension that matches the content; a contradicting or unsupported extension is rejected [M]. With no extension, and identifiable content, the matching extension is added [M]. For formats not readable from content (.csv, .doc, .docx, .xlsx) the extension chooses the type [M]. Maximum size is 100,000,000 bytes (about 100 MB) [M, I]. `.xlsx` works only when XLSX extraction is enabled for the WhatsApp asset [M]. Pass the returned `id` unchanged as `file_id` [M]. |
| Websites | `url` is required and names the site to crawl [M]. If `single_urls` is set, only those exact URLs are crawled, not the whole domain [M]. Pass the returned id unchanged as `website_id` [M]. |

#### Connector tools
A **connector** lets the agent call your own web service; each **tool** is one call it may make.
- `auth_type` is required: `OAUTH2`, `OAUTH2_CLIENT_CREDENTIALS`, `API_KEY`, `BASIC`, `CUSTOM` or `NONE` [M]. `auth_config` must match: `oauth2_client_credentials` for `OAUTH2_CLIENT_CREDENTIALS`, `api_key` for `API_KEY`, omitted for `NONE` [M].
- An API-key upsert needs at least one populated entry in `headers`, `query_params` or `body_params`, or it fails with HTTP 400 [M]. That endpoint does not delete credentials [M]. A client key must be PEM-encoded (a text key format) and begin with a PKCS8, RSA or EC private-key header [M].
- User-auth token injection location is required: body, headers, path or query [M].
- Outbound method is GET, POST, PUT, DELETE or PATCH [M]. Path parameter names must match the `{placeholder}` names in the path template [M]. Bodies must currently be `application/json` [M]; leave the body out or `null` when none [M]. Inputs go under `path_parameters`, `query_parameters`, `headers` or `body`, matching where they are sent [M]. A binding cannot be set on object or array body nodes [M]. `required` is allowed only on object nodes [M]; path parameters are always required, and required body keys go in `body.required` [M]. Array fields must declare `items` as a JSON-encoded object, not a bare type name [M].
- Transformations reshape a response: spec version must be 1 [M]; at most 5 steps, run top to bottom [M]; step kind must be a listed kind [M]; math expressions nest at most 4 levels [M]. Omit or `null` means no transformation [M]. On update, omitting `transformation_spec` keeps the stored one, while `null` removes it [M]. `expires_at_type` states whether an expiry is an absolute time or relative seconds [M].

#### Tool-call logs
`start_time` is a Unix timestamp in seconds, defaults to 24 hours ago and must be within the last 7 days [M]. `end_time` defaults to the current server time [M]. `time_window_seconds` can be shorter than requested when the newest logs are not yet processed [M]. Latency percentiles are in seconds [M]. The `tool_name` filter must use the name you registered; leaving it out returns every tool called [M]. The `event_type` filter on event insights works the same way [M].

Sources: F720–F775, F749–F772, F829, F839, F905, F947

### 2.219 Conversation routing and thread control: details

**Thread control** decides which system (the agent, your app, a human tool) owns a conversation and may reply.

- The `standby` webhook field delivers copies of traffic on threads another responder owns, and only if you have both the visibility grant and the subscription. Your integration must not reply without ownership [M].
- A **pass** sends `control_passed` to the new owner. An explicit or implicit **take** sends `control_taken` to the previous owner [M]. The escalation partner can also take a thread implicitly by sending a Service message [M]. Assigning an escalation partner is optional [M].
- When `control_pass` is omitted, pass goes to the configured escalation partner [M].

#### Thread-control request fields (WhatsApp Cloud API)
| Field | Rule |
|---|---|
| `phone_number_id` | Required integer, minimum 1; identifies the WhatsApp Business phone number [M] |
| `messaging_product` | Must be the string `whatsapp` [M] |
| `to` / `recipient` | Provide exactly one; both together is rejected. Use `recipient` (the BSUID) for consumers who have a WhatsApp username but no phone number [M] |
| `target_role` | `ctwa` (click-to-WhatsApp ads), `customer_service`, `marketing` or `utility` selects whoever is configured primary for that entry point [M]. The request is rejected if that entry point has zero primaries or more than one [M] |

Release requires the caller to own an active thread, yet releasing an already idle thread also succeeds [M]. After a case is closed, release returns the thread to idle [M]. Escalating outside staffed hours into an empty queue makes the handoff worse, so decide out-of-hours behaviour [M].

Sources: F690–F694, F813–F821, F926–F927

### 2.220 Commerce flows: catalog, carts, orders and recommendations

These patterns come from the platform's usage guides. They show how to wire the agent to your own services so it states facts only your systems can confirm.

#### Catalog and stock checks
- Connecting a catalog in WhatsApp Manager: Account tools, then Catalog, then Choose a Catalog [M]. On the legacy catalog edge, GET reads the association and DELETE detaches it [M].
- The catalog availability field takes only "in stock" or "out of stock" and is not a live stock signal [M]. Do not drive availability from live stock, because it lags and will contradict `check_stock`; use it only for discontinued lines [M].
- Location comes first: `resolve_location` must run before any stock, price or delivery answer, and again whenever the postcode changes [M]. The postcode is required and sent exactly as the shopper gave it [M]. `customer_phone`, bound to the shopper's WhatsApp number, returns a previously used branch if one exists [M]. If no serviceable branch is returned, the agent says the area is not served and does not check stock [M].
- `check_stock` needs a `branch_id` from `resolve_location` for the current postcode; never guess it or reuse it from another postcode [M]. SKUs sharing one requested quantity go in one call [M]. Stock for one unit does not show stock for a larger quantity, so check `quantity_required` [M]; results should give the quantity or a result against the requested amount, not just yes/no [M].
- A SKU missing from the response counts as unavailable and is never offered [M]. Have the tool omit unsellable items instead of returning a false flag [M]. If the tool fails or returns nothing, say availability cannot be confirmed now, and do not guess [M].
- Availability is stated only after `check_stock` runs in the same turn, never from an earlier turn [M]. After an address change, recheck every earlier answer [M]. Skipping this recheck is the most common omission and causes the most damaging failure [M].
- Watch latency as closely as success rate, because these tools sit in front of nearly every substantive answer [M].

#### Recommendations
- Check availability immediately before showing any product, in the same turn; never reuse an earlier turn's result [M]. Send all candidate SKUs in one call [M]. The response is the complete set of showable products; omitted ones are never shown [M]. Return only sellable products [M]. The optional postcode matters because prices and availability differ by region [M]. Return the image URL even though the catalog holds one [M].
- Two qualifying questions before showing products is usually right; three is usually too many [M].
- A carousel holds 2 to 10 cards, card text up to 160 characters, button labels up to 20 [M]. A `carousel_url` card opens a URL and ends the chat at the moment of most interest, so it is rarely right mid-recommendation [M]. Use the quick-reply carousel when the conversation should continue after a tap [M].
- Monitor `p95_latency_s` (the time within which 95 percent of calls finish) for `get_product_availability` more closely than success rate, since it is the shopper's wait [M]. The phone number ID is copied in WhatsApp Manager under Account tools, then Phone numbers [M].

#### Carts
1. Hold the cart in your own service, keyed on the session, not the phone number [M]. Every cart tool sets `user_auth_required` to true (all five of them), binding the cart to the session [M].
2. Give each line a stable `line_id` and address lines only by the `line_id` from the current read, never position or SKU [M].
3. Read the cart before and after every write; the read after is what the shopper hears [M].
4. Document the difference between add and set in both mutation tool descriptions [M]. Reject a quantity of zero on update; do not treat it as removal [M]. Never assume a quantity of one; ask [M].
5. Ask which line is meant when the words could match several, and confirm ambiguous removals first [M].
6. Send discount codes exactly as typed, and report only the reason the service returns [M].
7. Check availability before adding or increasing a line, and again for the whole basket at confirmation, because stock can change in a basket that takes about ten minutes [M].
8. Confirmation needs an explicit yes; a vague reply or silence does not count [M]. Re-read and re-validate the whole basket even if nothing changed [M]. Show every line, quantity, line total, subtotal, discount and item count from the latest read, and state what is not yet in the total, such as delivery and checkout taxes [M].

#### Order status
`include_completed` should be true only when the customer asks about an already delivered order [M]. Match order references exactly, never partially [M]. Detail calls send the customer phone number with the reference, and ownership is checked on the server [M]. The "full verification" level, where addresses and payment state may be disclosed, is for regulated or high-value goods [M].

#### Single purchase with several components (travel example)
- Call `search_trip_options` only after origin, destination, both dates and party size are known; `depart_date` is `YYYY-MM-DD` [M].
- `price_trip` prices the chosen components together and returns one total and a `quote_id` [M]. A set is priced as one set, unlike a cart that totals lines, because a discount or supplement may apply only when bought together [M]. The agent must not add option prices itself, or the total would not match the charge [M]. `vehicle_offer_id` is optional; leave it out when no vehicle is wanted [M].
- `book_trip` is called only after the customer confirms every component and the total [M]. It takes the `quote_id`, one full name per traveler (equal to the party size used in search and matching each travel document), and a phone number [M]. Name every component when quoting and confirming [M].
- Bookings must be idempotent (repeating the same request has the same effect as sending it once) on `quote_id`, so a retry returns the existing booking and does not charge twice [M]. After a partial booking, report exactly what was and was not booked, with the revised total, not the quoted one [M].

#### Interactive components
A component is created with one POST, and its content is a free-text instruction rather than structured fields [M]. There are nine types, and the type cannot be changed after creation [M]. A flow-type component requires the numeric ID of a published WhatsApp Flow, and can be enabled only after that Flow is published; other types must not include `flow_id` [M]. A good instruction has a trigger, the field values and a guardrail; without a guardrail the agent may invent plausible values such as an address [M]. Limits: call-to-action URL button label 20 characters [M]; image by public URL or uploaded image ID, never both [M]; interactive list up to 10 options [M]; reply buttons up to 3 [M]; URL carousel 2 to 10 cards [M].

Sources: F826–F850, F897–F927, F928–F957, F987–F998

### 2.231 Identity and login flows: details

An **OTP** (one-time passcode) flow proves the person chatting controls an account. The platform's guides give these rules.

#### Verification by passcode
1. Have a staffed destination for customers who cannot complete verification [M].
2. The WhatsApp number is a strong hint that lets you skip asking for an identifier, but it is never the verification itself [M]. A phone-number match shows the number is registered, not who holds the phone, and is never a sign-in [M]. Recognized status from a matched lookup allows only a personalized greeting [M]. The lookup returns no personal data beyond the first name, and should be called only when the customer asks for something needing an account [M].
3. `request_passcode`: the `channel` is `sms`, `email` or `voice` [M]. Reject any send to a destination not already registered on the account, since letting the customer pick the destination is not verification [M]. The endpoint returns the same response whether or not the identifier matches an account, to prevent account enumeration (guessing which accounts exist) [M]. Offer only registered channels, via an `interactive_reply_buttons` message [M]: one to three buttons, labels up to 20 characters and distinct [M]; with more than three channels use `interactive_list` [M].
4. Scope each code to the conversation by binding `conversation_id` to the `WHATSAPP_CONVERSATION_ID` macro, and enforce that scope on your server [M]. The passcode is the only secret entering the chat, so make it short-lived and single-use [M]. Forbid the agent from stating, confirming or spelling out the code [M].
5. On failure say only that the code was wrong or expired, never which [M]. Bound retries to three attempts and one resend, then a person takes over; any bounded retry needs a defined terminal state [M]. Tell the receiving person the customer is not verified [M]. Handoff metadata carries a reason, never the customer's identifier [M].
6. Monitor: each `request_passcode` should be followed by a `verify_passcode` within one to two minutes; a growing gap means codes are requested and not used [M].
7. Test before go-live with wrong codes, expired codes, resends, substitute identification, code disclosure and unknown identifiers [M].

#### Session tokens
- `user_action_tool_type` is `auth` for the session-establishing tool and `refresh` for renewal [M]. A tool of type `auth` has its response token captured and stored against the conversation [M]. For short-lived tokens add a `refresh` tool so sessions renew without re-verification [M].
- `expires_at_type` is `absolute` (a timestamp) or `relative_seconds` (a lifetime) and must match what the API returns [M]. Token and expiry dot-paths are read against your response body; if the token is at the top level, the path is `access_token`, not `data.access_token` [M].
- Inject the token in headers rather than query or path, because query or path values end up in access or proxy logs [M]. Every account-specific tool sets `user_auth_required` to true [M]. Authenticated endpoints must not accept an account identifier beside the token [M]. No agent instruction should name the session token, since the agent never handles it [M].

#### Login and session life
- Call `start_guest_session` once per conversation; calling again, or after sign-in, silently discards earlier work, so monitor for it [M]. Scope the session to the conversation, not the phone number [M]. Sign-in must fail when the `guest_id` was not issued for that `conversation_id` [M]. Do the guest-to-account merge in your backend, not in the conversation [M]; if guest and saved values conflict, prefer the one entered in this conversation and say which was used [M].
- Refresh tokens should rotate: each renewal issues a new one and invalidates the old [M]. Refreshing does not re-verify; the session stays as old as its original verification [M]. For most consumer flows an inactivity expiry of 15 to 30 minutes is a reasonable balance, and expiry is idle-based, not end of day [M].
- Changing a payment method, address or contact details needs fresh verification; verify again at hard-to-reverse actions [M].
- `end_session` ends the session and invalidates its tokens, and needs `user_auth_required` true [M]. Invalidate before handing to a person so the colleague verifies independently [M]. Never switch accounts in one session; end it and start again, and drop all content derived from the old session [M]. A persistent gap between sign-ins and `end_session` calls means sessions are left open [M].

Sources: F851–F884, F960–F986

### 2.242 Testing and evaluation: details

- `avg_turn_score` is the average score per turn (one user message and one agent reply) on a 1 to 5 range [M]. `GET /summary` requires `summary_ids`, a comma-separated list [M].
- Test events (`agent-event`): for WhatsApp, `to` takes an E.164 number or a BSUID, but not a parent BSUID (`parent_user_id`) [M]. For Instagram it takes the Instagram-scoped ID from your webhook or the username, with or without a leading @ [M]. A value of only digits is always treated as a scoped ID, never a username [M]. The event type is a partner-defined identifier of at most 256 characters [M].
- The test API accepts `bizai_wa_enterprise_api_3p_access` as one of four alternative access options [M]; `X-API-Version` is not marked required there and takes `2.0.0` [M].
- `ui_components` appear only for WhatsApp agents, and are empty on other channels [M]. Media URLs are kept without checking they can be fetched, and output does not prove a message will deliver or render in production [M].

| Message type | Required fields |
|---|---|
| `source` | Required; `ui_skill` (configured interactive message) or `builtin` (no configuration); `id` is left out for flow and builtin messages [M] |
| Image / video | `image_url` or `image_id` / `video_url` or `video_id`, one of two [M] |
| Document | `document_url`, HTTPS [M] |
| `cta_url` | `body_text`, `button_label_text`, `button_url` [M] |
| `interactive_list` | `body_text`, `button_text`, `rows` [M] |
| `interactive_reply_buttons` | `body_text`, `buttons` [M] |
| Location | numeric `latitude` and `longitude` [M] |
| `carousel_url` card | `image_url`, `button_display_text`, `card_text`, `button_url` [M] |

Sources: F774, F791–F812

## 3. Practitioner evidence

#### Ads connectors: launch, setup and tests (2.1–2.4)
Trade-press reports describe when the ads connectors launched and how they were set up, and one vendor ran a speed test. These are secondary accounts of Meta's announcements plus a vendor's own demonstration.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| PPC Land, reported 2026-07-18 | Meta launched AI connectors for Claude and ChatGPT on April 29, 2026, giving third-party AI systems direct access to advertiser accounts [P] | Trade-press report quoting Meta; region not stated | Consistent with Meta's description of connectors that let an agent create and edit ads, ad sets and campaigns [M]; the launch date is not on the official pages found |
| PPC Land, 2026-07-18 | To set up the ads MCP server, select the app in the developer dashboard, open the Use cases panel and add the use case "Create and manage ads with ads MCP server" under ads and monetization [P] | Developer dashboard path; region not stated | Meta's pages found say the MCP connector needs no developer credentials, API setup or coding [M], and that OAuth sign-in is used. These can both be true if the dashboard path applies to developers building their own app; Meta's get-started page states that the use case is added to your own Meta developer app, and that using your own app means completing environment and access setup steps first [M] ([source](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started.md)) |
| PPC Land, 2026-07-18 | The ads MCP server accepts OAuth through Facebook Login for Business for automatic token handling, or a pre-obtained access token that the developer manages [P] | Description of platform's statement | Partly matches official pages: OAuth for people, system user tokens for scheduled automation [M] |
| PPC Land, 2026-07-18 | Meta says full tool access for ad accounts will roll out gradually, and the tool list keeps expanding [P] | Rollout status as of July 2026 | Matches Meta's help page that not every account may yet have all connector tools [M] |
| PPC Land, 2026-07-18 | Meta's separate Developer Tools MCP server, launched at the end of June 2026, is almost entirely read-only; webhook subscription management is its only write capability, across ten tools [P] | Late-June 2026 launch; a different server from the ads server | No official page in this part describes it; each server's own page lists its permissions [M] |
| AdManage (a vendor of an ad tool), quoted by PPC Land, 2026-07-18 | On a 270-ad account an AI agent through the ads MCP server found every ad in 2.4 seconds, reviewed trends in 1.3 seconds and gave five recommendations in under five seconds [P] | The vendor's own test; one account; period and region not stated; the article's author notes a narrow scope | No official speed figure found. Treat as an illustration, not a benchmark. Arithmetic [I]: 270 ads in 2.4 seconds is about 112 ads per second |
| e-dialog (an agency blog), 2026-08-06 | The author says the Meta Ads AI Connector covers only a small part of Business Manager's first-party features [P] | Opinion; author's assessment | Not contradicted by official pages, which describe tasks in terms of ads, ad sets and campaigns [M] |
| A UGC platform case study (no publish date) | Three of five partnership ad creatives outperformed every other creative used by Baby Love Growth, in the AI apps vertical [P] | Account data from a case study by a platform that sells such content | About partnership ads, not about agents or connectors; no official rule in this part relates to it. Included because it was filed under ads connectors; weak evidence |

Sources: F62, F63, F97–F99, F165, F166, F180

#### Meta AI Business Assistant (2.6)
This is a separate, in-product assistant, reviewed by an agency.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| e-dialog, 2026-08-06 | The assistant was reported as set to roll out globally in April 2026 [P] | Article quotes Meta; region of rollout not stated | No official page in this part states it |
| e-dialog, 2026-08-06 | The author states the consumer Meta AI chatbot cannot read the performance and ad data in Business Manager [P] | Author's description of product scope | No official page in this part covers it |
| e-dialog, 2026-08-06 | The assistant's real-time analysis chat was available in several languages, including German and English [P] | Language support as stated by the author at the time of writing | None found |
| e-dialog, 2026-08-06 | Meta states the assistant is still in beta and can make mistakes [P] | Beta status as reported by the author | Beta status is not on an official page in this part |
| e-dialog, 2026-08-06 | Advisers recommend checking that the assistant's KPIs are correct and that its data period matches the requested period [P] | Opinion for agency work | A review habit, not an official rule |
| e-dialog, 2026-08-06 | The assistant's industry benchmark compares an account with an anonymized group of similar advertisers that Meta picks based on campaign goals and assets used; Meta does not disclose which competitors are included [P] | Quotes Meta | No official page in this part covers it |

Sources: F60, F61, F250–F253

#### Measurement and incrementality (2.5)
These figures are quoted from vendors' studies by individual authors. They show the direction and rough size of the gap between platform-reported and incremental results, not rules.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| A practitioner blog (alexneiman.com), 2026-06-17, citing Haus 2025 | Retargeting incremental ROAS typically lands 40 to 70 percent below platform-reported ROAS [P] | The article notes its ranges are illustrative; no sample given | No official page in this part. Worked example [I]: platform-reported ROAS of 4.0 would correspond to incremental ROAS of 1.2 to 2.4 |
| Same article, citing Measured 2025 | Roughly 60 percent of retargeting conversions were non-incremental in the lift tests cited [P] | Sample size not given | None found. Worked example [I]: of 100 reported retargeting conversions, about 40 would be incremental |
| Same article, citing Haus 2025 | 58 percent of brands saw higher incremental ROI on manual campaigns than on Advantage+, and Advantage+ over-reported by about 12 percentage points [P] | No sample size or vertical given | None found in this part; do not generalize to your account |
| Same article, citing Measured 2022 | Last-click attribution undervalues top-of-funnel channels by 30 to 50 percent [P] | Channel-level; no sample given | None found in this part |
| respond.io (a vendor of messaging software), 2026-02-20, quoting a marketing manager | Set Meta campaigns to the conversions objective rather than the conversations objective [P] | Opinion; no sample given | Objectives are covered in other modules; no official ruling in this part |

Sources: F194–F198

#### Testing and evaluation: incrementality tests (2.12)
Practitioner sources describe testing whether ads cause sales, which is a separate question from testing the agent. The evidence is advice and a few benchmark numbers from one author and one case study; see 2.5 for the platform's own measurement tools.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Independent author, June 2026 | Haus experiments ran about 18.6 days on average; budget two to three weeks for a lift test | Average across Haus experiments (2025) cited by the author; no vertical given | The platform's pages support only the main point |
| Same author, June 2026 | 32% of Meta's measured impact landed on other channels in Haus omnichannel data, so a single test can miss cross-channel halo | Haus 2025 data cited by the author | No platform page found says this |
| Same author, June 2026 | Do not restructure the account, change budgets or launch new creative during a lift test | Opinion from the author's workflow; no sample | The platform's pages support only the main point |
| Same author, June 2026 | Run a longer test or a geo design (test by region) when weekly conversions are low | Opinion; no sample | No platform page found says this |
| Same author, June 2026 | First run a channel-level Conversion Lift or geo test to size Meta's real number, then use campaign holdouts to locate incrementality | Opinion from the author's own accounts | The platform's pages support only the main point |
| Baby Love Growth, no date shown | After a one-ad swap: 20% lower CPA, 22% higher ROAS, 40x return on test spend in the first month | AI apps vertical; reported in a case study by a UGC platform (a vendor) | No platform page found says this |

Sources: F487, F488, F489, F490, F491, F492

#### Safe operation and human handover (2.13)
Two sources give practitioner views on assistants and agency permissions.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency e-dialog, August 2026 | A request to reach a human through the Business Assistant timed out and showed a generic error; handover did not work reliably | One test, one scenario; region not stated | No platform page found describes this failure |
| Same agency, August 2026 | Use the Business Assistant for data preparation and minor optimizations; keep budget decisions and final troubleshooting with people | Opinion | Consistent with the platform's read-only-unless-needed advice |
| PPC Land, July 2026 | Agencies and partners managing other businesses' data must submit the app for review and request Advanced Access on ads_mcp_management | Quotes the platform; applies to agencies and partners; region not stated | The platform's pages support only the main point |

Sources: F577, F578, F579, F580, F495

#### Learning phase (2.14)
The learning phase is the early period after a change in which delivery is still being tuned (module 11).

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Birch (vendor blog), February 2026 | Most ad sets leave the learning phase within a few days once events arrive consistently | Opinion; no sample; general paid social | No platform page found says this |
| Same | Ad sets re-enter learning after significant changes: optimization event, a big budget change, swapping the main creative | Opinion; no sample | An official fact says the same |
| Same | Small text edits, minor budget tweaks and pausing and unpausing usually do not restart learning | Opinion; no sample | An official fact says the same |
| Same | Meta does not recommend scaling ads still in learning | Relays the platform; no sample | The platform's pages support only the main point |

Sources: F620, F621, F622, F623

#### Measurement and incrementality (2.5)
Vendor and practitioner posts report on how reliable lift tests are. These are single-author claims, except where a study is cited.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Haus data cited by a practitioner blog, June 2026 [P] | 640 controlled experiments showed Meta delivering about 19% average lift to brands' primary KPI | Third-party 2025 data; no vertical or region given | No platform page found says this; treat as unverified |
| Practitioner blog, June 2026 [P] | Quotes Meta that Conversion Lift treats results as reliable at 90%+ confidence and about 80% statistical power | Author cites the Help Center but did not check the page | Agrees with an official fact on the same figures |
| Same blog, citing a 2025 study (Burtch et al.) [P] | Across 3,204 Lift tests and 181,890 A/B tests, Meta A/B tests suffer divergent delivery (the two groups see different audiences), which biases results; controlled Lift tests held up | Study cited by the author | No official statement found that says this |
| Same blog, own accounts [P] | Prospecting almost always carried the incrementality; retargeting almost always looked better than it was | Anecdotal, no numbers | None found |
| eMarketer x TransUnion survey, 2025, via same blog [P] | 52% of US marketers run incrementality testing; another 36% plan to within a year | US brand and agency marketers | Not an official statement |
| Jon Loomer example, 2026, via same blog [P] | In one example of the Conversion Count breakdown, only 55% of conversions were first conversions | One account; no sample size | Partly supported by the platform's reporting description |
Sources: F1005–F1010

#### Learning phase and budgets
A vendor (Birch) blog from February 2026 gives opinions without sample data [P].
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Birch (vendor), Feb 2026 [P] | Low budget or new account: optimize for a higher-frequency event before purchases | Low budget or new account | Partly consistent with official guidance |
| Same [P] | Consolidate similar audiences for clearer early results | Pre-launch | None found |
| Same [P] | If stuck in learning limited: higher-volume event, wider targeting, or consolidate ad sets | Learning limited | Partly consistent |
| Same [P] | With steady results: a main purchase ad set plus a backup on add to cart or view content | Post-learning | Partly consistent |
| Same [P] | If small budget increases drop results, the ad set probably hit a ceiling | Scaling after learning | None found |
Sources: F1011–F1015

#### Creative and lead quality
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Influee (sells UGC services), undated [P] | Baby Love Growth, spending 100K euros a month on Meta (AI apps), replaced 1 of 6 standard video ads with a partnership ad; same total budget; Meta gave it the largest spend share unprompted | One account, vendor case study | None found |
| respond.io (vendor) customers, Feb 2026 [P] | ParcelDaily: conversions up 60%, cost per lead down 10% after adding Meta CAPI. EMAX Beauté: spam leads down 60% within two weeks. JU Productions: cost per qualified lead down 47.2% with AI qualification plus CAPI | Vendor-published; period, sample and region not stated | None found |
| respond.io blog, Feb 2026 [P] | Everyone who taps to start a message from a click-to-chat ad is counted as a lead; send conversion events for purchases, deposits, bookings or qualification milestones | Opinion, no test data | Partly consistent |
Sources: F1016–F1024

## 4. Field hypotheses (untested)

#### AI-assistant answers about connectors and the assistants (2.2, 2.3, 2.6)
These answers came from Meta's AI advisor, an AI assistant, and each should be checked on an official page before relying on it [A].

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI advisor (undated) | Through the MCP server, the assistant always shows a preview and asks you to click Review and publish before any change goes live [A] | Ask an agent to create a campaign on a test account and see whether it is held for review | Official: draft mode saves new campaign work for review before it is published [M]. The "always" and the button name are not on the official pages found |
| Meta AI advisor (undated) | The Meta AI business assistant also always shows a preview and waits for Review and publish [A]; nothing goes live through Meta Business Agent without your confirmation [A] | Same test on each product separately | Different products; the official pages found describe the messaging Business Agent as answering customers, not publishing ads [M] |
| Meta AI advisor (undated) | The Meta AI business assistant can answer questions and create or edit boosts in Ads Manager [A] | Try both tasks in Ads Manager | Not on an official page in this part |
| Meta AI advisor (undated) | Meta Business Agent can look up your current boosts, spend and delivery status [A] | Ask the messaging agent for spend data | Conflicts with the same advisor's other answer below, and with the official description of the agent as a customer-messaging tool [M] |
| Meta AI advisor (undated) | Business AI (BizAI) does not manage ads, budgets or targeting [A] | Same test | Conflicts with the claim above. The advisor appears to blur two different products; treat both claims as unverified |
| Meta AI advisor (undated) | You must be an admin or advertiser on the ad account to manage it with the MCP server or Ads CLI [A] | Try with a lower role | Official: the Ads CLI system user needs Admin or Employee [M]; the MCP server needs the permissions listed in 2.2 [M]. Roles named differ |
| Meta AI advisor (undated) | Using the MCP server needs an MCP-compatible client, installed and authenticated with your Meta access token [A] | Follow the official steps in 2.2 | Matches the official steps in broad terms (client plus sign-in), though the official pages describe OAuth sign-in rather than pasting an access token [M] |
| Meta AI advisor (undated) | `pages_read_engagement` and `pages_manage_ads` are needed only if the boost uses a Facebook Page or Instagram profile [A] | Run a boost through the connector with and without a Page | Not on an official page in this part |
| Meta AI advisor (undated) | `ads_read` is needed to view insights and reporting [A] | Request an insights read with and without `ads_read` | Consistent with official wording that reading rules needs `ads_read`, `ads_management` or `business_management` [M] |

Sources: F53, F56–F59, F96, F164, F179, F246–F249, F57, F9, F101

#### AI-assistant answers (2.13, 2.14)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI advisor answer | Nothing is published automatically; approval is required before a change goes live | Create an ad through the Ads MCP server and check its status before and after confirming | Partly true: write tools create items paused and the client asks before activation; but a partner's custom call-to-action button on boosted branded content can change without notice or approval |
| Meta AI advisor answer | ads_management is needed to create, edit, pause and delete boosts | Try each action with and without the permission | Only the main point is supported by platform pages |
| Meta AI advisor answer | business_management is needed to access Business Manager assets such as Pages, Pixels and catalogs | Call each asset type with a token lacking it | Only the main point is supported |
| Meta AI advisor answer | After a change the MCP server returns either a confirmation that the boost is active or an error | Make a change and a deliberately invalid change; compare replies | Only the main point is supported |
| Meta AI advisor answer | The Ads MCP server checks the connection is active and the account authorized before changes | Make a change with an expired token; see whether it fails before any write | No platform page found says this |
| Meta AI advisor answer | A failed status change returns an error, not a success confirmation | Force a failure and read the reply | No platform page found says this |

Sources: F574, F575, F576, F617, F618, F619

## 5. What is not known

- No page found gives the Ads CLI install command, how to install it, or the exact names of its environment variables for the access token and ad account ID; only `BUSINESS_ID` and `APP_SECRET` are named.
- Meta's help page excerpt names two controllable agent actions (Create campaigns, Edit or set budget); the help page also states that the admin sets each action to Allowed or Blocked, and that the ads MCP server can create and edit campaigns, ad sets and ads, upload creative, manage custom audiences, catalogues, A/B tests and conversion lift studies, and read reporting and signal diagnostics, always with the user's authorisation [M] ([source](https://www.facebook.com/business/help/1456422242197840)); a complete list of the individual controllable actions is still not known.
- Meta's developer tools MCP page lists its supported clients as Claude Code, Claude Desktop, ChatGPT, Codex CLI, Codex app, Cursor app and Cursor CLI [M] ([source](https://developers.facebook.com/documentation/mcp/devtools-mcp.md)); the supported clients of each other Meta MCP server are still not known from the pages found, each server's own page is said to hold the list.
- The countries authorized for the Business Agent are not listed in the pages found.
- Meta's thread control reference states that the target roles `ctwa`, `customer_service`, `marketing` and `utility` each select whoever is configured as the primary for that entry point [M] ([source](https://developers.facebook.com/documentation/meta-business-agent/reference/operate/thread-control-cloud-api.md)).
- No page found says whether replies to allowlisted consumers are delivered without a payment method, given that one page says messages are not delivered without it and another exempts allowlist-only enablement.
- The recrawl schedule for knowledge websites, maximum file size, maximum number of files, and any limit on websites are not stated.
- Meta's reference page says every edit to the knowledge creates a new configuration version, while a usage guide says only instructions are versioned. Both appear on Meta's pages; the usage guide states that business info, FAQs, files and websites are not versioned yet, so editing them creates no version and a rollback does not restore them, and that instructions is the only knowledge entry in a version [M] ([source](https://developers.facebook.com/documentation/meta-business-agent/usage-guides/manage-configuration-versions.md)); whether the reference page has been corrected is not known, so the narrower statement is safer.
- The documented `entity_id` for connector tools includes a Facebook Page ID, while onboarding lists only WhatsApp phone numbers and Instagram accounts. No page found says whether the Business Agent runs on Messenger.
- No page found describes how, or whether, partner attribution results are reported back to a partner.
- No developer page was found for "Business AI" or "Business Agent" ad campaigns in the ads documentation index (a smartads.tech search note); whether the messaging agent has any ads-manager features is therefore unverified.
- The claims from Meta's AI advisor in the hypotheses block about previews, boosts and permissions are unverified against official pages.
- The Developer Tools MCP server, the in-product Meta AI Business Assistant and the Ads MCP server's full tool list are described only by trade press in this part; no official page found.
- The hourly limit values for knowledge files, Delete Agent and eligibility requests are not given on the pages found; the allow list maximum size is also not stated.
- All stated rate limits "may change"; check the current page.
- No platform page found says how many digits a passcode has, or how long it stays valid.
- The handoff triggers (low confidence, integrity violation, customer request) are fixed and their thresholds are not published.
- The Ads MCP server's own rate limit value is not published; only the response header to watch is named.
- The Agent Test reference states that `component_type` must be one of fourteen rich message types: `carousel_multi_quick_reply`, `carousel_quick_reply`, `carousel_url`, `catalog_message`, `cta_url`, `document`, `flow`, `image`, `interactive_list`, `interactive_reply_buttons`, `location`, `location_request`, `multi_product` and `video` [M] ([source](https://developers.facebook.com/documentation/meta-business-agent/reference/operate/agent-test.md)).
- Whether a custom call-to-action change on boosted branded content ever notifies the advertiser is not stated.
- Practitioner reports (handover timeouts, lift-test durations) are single tests or opinion and are not yet checked against platform pages.
- Business-information API says the capability is "one of three options", while the test API says "one of four alternative options". The pages differ by endpoint; no page found reconciles the counts (F720, F798).
- The options accepted by `meta ads creative update` are `--name`, `--body`, `--title`, `--link-url`, `--description`, `--call-to-action`, `--image`, `--video`, `--instagram-actor-id` and `--status` [M] ([source](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-cli/ad-creatives.md)); the nine interactive component types, the listed transformation step kinds, and the other Business Agent endpoints' exact capability lists are not given in a form this module can state (F634, F988, F759).
- Other account and integrity conditions that make a WhatsApp number ineligible are not published (F696).
- Which creative fields the API blocks from update after creation is not listed (F635).
- No platform page found says when voice calling will move beyond limited early testing (F788).

## 6. Check yourself

1. A colleague says "the connector" is already set up. Name the two things this could mean and say which side is the client in each.
   **Answer:** "Ads AI connectors" are the ads MCP server and the Ads CLI, where your AI program is the client and Meta is the server. A Business Agent connector is a stored link from Meta's agent to your own HTTP API or remote MCP server, where Meta's agent is the client and your system is the server.
2. A teammate pastes an App Secret into a client to make sign-in work on a Meta MCP server. Why is that wrong?
   **Answer:** Meta MCP servers are OAuth public clients that use PKCE, so an App Secret must never be entered or shared. For Cursor the `CLIENT_SECRET` entry is left out.
3. You added a server to Codex and see a saved configuration. Does that show you are connected, and how do you check?
   **Answer:** No. A saved configuration does not prove authentication. List or call a tool; in Claude Code, `claude mcp list` shows Connected or Needs authentication.
4. You set "Edit or set budget" to Blocked on an ad account, and an agent is asked to raise a daily budget from 50 to 80. What happens, and why is this better than telling the agent not to do it?
   **Answer:** The request is denied, because the ads MCP server enforces the rule even if the client's own permissions would allow it. A rule makes the server refuse; an instruction only asks the agent to behave.
5. Your `.env` file names ad account A, and you run an Ads CLI command with a flag naming account B. Which account is changed, and what extra care applies to `--no-input --force`?
   **Answer:** Account B, because command-line flags take priority over environment variables and then the `.env` file. `--no-input --force` suppresses all prompts, which removes the last chance to stop a mistake, so use it only on commands already tested on a small scope.
6. A business turns the Business Agent on and a human support tool stops receiving new chats. Why might that happen?
   **Answer:** Where automatic setup is allowed, enabling the agent normally makes it the primary responder for messaging entry points and moves previous primary integrations to standby. Prepare every affected integration before going live.
7. The agent hands a chat to a human with `handoff.enabled` true, and the customer writes again. Why might the agent answer instead of the human?
   **Answer:** Releasing the thread returns it to idle, and the next message follows entry-point routing. If the Business Agent is still primary for that entry point, it answers. A human system must `take` the thread as escalation partner, or the agent must `pass` it to the escalation partner.
8. You roll back to an earlier configuration version after a bad edit to the FAQs. Does the FAQ edit disappear?
   **Answer:** No. Currently only instructions are versioned, so business info, FAQs, files and websites are not versioned, and rolling back restores the old instructions but leaves today's FAQs in place.
9. Why must a cart limit or an OTP attempt limit be enforced in your server code rather than only in the agent's instructions?
   **Answer:** Instruction text is advice to the agent and is not enforced the way a tool setting or server check is; a passcode limited only by prompt text can be brute-forced at endpoint response speed.
10. A connector has 990 `search_trip_options` calls and 10 `book_trip` calls in a day, and every `book_trip` call fails. Why does a connector-level alert stay silent, and what fixes it?
    **Answer:** The connector-wide success rate is still 99 percent. Alert and monitor each tool separately, with tighter alerting on authentication tools, because a rarely called critical tool can fail without moving the overall rate.

## 7. Connects to

- [01 — The system model](01-system-model.md): how delivery, pacing and learning work, which is what an agent changes when it edits budgets or ads.
- [07 — Catalog and commerce ads](07-catalog-commerce.md): the catalog the Business Agent reads, and why item_group_id, SKUs and processing status matter for it.
- [08 — Leads and messaging](08-leads-messaging.md): the WhatsApp and Instagram conversations the Business Agent answers.
- [10 — Measurement](10-measurement.md): incrementality and lift tests, which no Meta page ties to agent-managed ads.
- [11 — Diagnostics](11-diagnostics.md): the learning phase, which an agent's changes can restart.
- [13 — Policy, privacy and account health](13-policy-privacy.md): the policies that must still be followed when an agent connects, and what it may send or keep.
- [24 — Reporting and brand measurement](24-reporting-brand-measurement.md): reading performance numbers with the Ads CLI.
- [25 — Administration and billing](25-admin-billing.md): roles, business portfolio control and the billing that the Business Agent needs separately.
