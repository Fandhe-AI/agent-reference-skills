---
source: https://docs.grok.com/build/agents-window/models-and-pricing
---

# Models and pricing

Grok Build supports frontier models from Anthropic, Google, SpaceXSI, and more. It is sold as part of The X Subscription (one subscription for Grok, Grok Build, and X). Paid plans include a weekly pool of usage for included models, shared across Grok and Grok Build; third-party models aren't included.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/subagents

```text
composer-2.5[fast=false]
```

## Options / Props

### Plans

| Plan | Included usage | Third-party models |
| :--- | :--- | :--- |
| **Free** | Limited | Not available |
| **Plus** | Base | Not available |
| **Premium** | 4x Plus | API list price, from prepaid credit |
| **Super** | 15x Plus | API list price, from prepaid credit |
| **Ultra** | 50x Plus | API list price, from prepaid credit |
| **Teams** | Matches the seat's tier | API list price plus the Grok Build Token Rate on eligible models |
| **Enterprise** | Pooled | API list price plus the Grok Build Token Rate on eligible models |

### Included models (rates apply for additional usage beyond the weekly pool; per million tokens)

| Model | Provider | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- | --- |
| Composer 2.5 | SpaceXSI | $0.5/M | - | $0.2/M | $2.5/M |
| Composer 2.5 (Fast) | SpaceXSI | $3/M | - | $0.5/M | $15/M |
| Grok 4.5 | SpaceXSI | $2/M | - | $0.5/M | $6/M |
| Grok 4.5 (Fast) | SpaceXSI | $4/M | - | $1/M | $18/M |
| Grok 4.6 | SpaceXSI | $2/M | - | $0.5/M | $6/M |
| Grok 4.6 (Fast) | SpaceXSI | $4/M | - | $1/M | $12/M |
| Grok 4.7 | SpaceXSI | $2/M | - | $0.5/M | $6/M |
| Grok 4.7 (Fast) | SpaceXSI | $4/M | - | $1/M | $12/M |
| Grok 4.7 500k | SpaceXSI | $4/M | - | $1/M | $12/M |
| Grok 4.7 500k (Fast) | SpaceXSI | $6/M | - | $1.5/M | $18/M |

### Third-party model pricing (per million tokens)

| Model | Provider | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | Anthropic | $8/M | $10/M | $0.2/M | $40/M |
| Claude Haiku 5.5 | Anthropic | $0.1/M | $0.125/M | $0.01/M | $0.5/M |
| Claude Opus 5.5 | Anthropic | $4/M | $5/M | $0.2/M | $20/M |
| Claude Sonnet 5.5 | Anthropic | $2/M | $2.5/M | $0.1/M | $10/M |
| Gemini 3.1 Pro | Google | $2/M | - | $0.2/M | $12/M |
| Gemini 3.8 Flash | Google | $0.75/M | - | $0.075/M | $3.75/M |
| Gemini 4 Argon | Google | $4/M | - | $0.2/M | $20/M |
| Gemini 4 Carbon | Google | $4/M | - | $0.2/M | $20/M |
| Gemini 4 Hydrogen | Google | $1.5/M | - | $0.075/M | $7.5/M |
| Gemini 4 Neon | Google | $3/M | - | $0.15/M | $15/M |
| GPT-6 Astra | OpenAI | $10/M | $12.5/M | $1/M | $50/M |
| GPT-6 Luna | OpenAI | $0.1/M | $0.125/M | $0.01/M | $0.5/M |
| GPT-6 Sol | OpenAI | $2/M | $2.5/M | $0.2/M | $10/M |
| GPT-6.1 Sol | OpenAI | $2/M | $2.5/M | $0.1/M | $10/M |
| GPT-6.1 Terra | OpenAI | $1/M | $1.25/M | $0.05/M | $5/M |
| GPT-6.2 Astra | OpenAI | $8/M | $10/M | $0.4/M | $40/M |
| GPT-6.2 Sol | OpenAI | $2/M | $2.5/M | $0.1/M | $10/M |
| Muse Wonder | Meta | $4/M | - | $0.2/M | $20/M |

### Older third-party models (no longer in the model list; a model you can still pick bills at these rates)

| Model | Provider | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- | --- |
| Claude 4 Sonnet | Anthropic | $3/M | $3.75/M | $0.3/M | $15/M |
| Claude 4 Sonnet 1M | Anthropic | $6/M | $7.5/M | $0.6/M | $22.5/M |
| Claude 4.5 Haiku | Anthropic | $1/M | $1.25/M | $0.1/M | $5/M |
| Claude 4.5 Opus | Anthropic | $5/M | $6.25/M | $0.5/M | $25/M |
| Claude 4.5 Sonnet | Anthropic | $3/M | $3.75/M | $0.3/M | $15/M |
| Claude 4.6 Opus | Anthropic | $5/M | $6.25/M | $0.5/M | $25/M |
| Claude 4.6 Sonnet | Anthropic | $3/M | $3.75/M | $0.3/M | $15/M |
| Claude 4.7 Opus | Anthropic | $5/M | $6.25/M | $0.5/M | $25/M |
| Claude Fable 5 | Anthropic | $10/M | $12.5/M | $1/M | $50/M |
| Claude Fable 5.1 | Anthropic | $10/M | $12.5/M | $0.25/M | $50/M |
| Claude Opus 4.7 (fast mode) | Anthropic | $30/M | $37.5/M | $3/M | $150/M |
| Claude Opus 4.8 | Anthropic | $5/M | $6.25/M | $0.5/M | $25/M |
| Claude Opus 5 | Anthropic | $5/M | $6.25/M | $0.5/M | $25/M |
| Claude Sonnet 5 | Anthropic | $2/M | $2.5/M | $0.2/M | $10/M |
| DeepSeek V4.1 Flash 1017 | DeepSeek | $0.3/M | - | $0.006/M | $1.2/M |
| Gemini 2.5 Flash | Google | $0.3/M | - | $0.03/M | $2.5/M |
| Gemini 3 Flash | Google | $0.5/M | - | $0.05/M | $3/M |
| Gemini 3 Pro | Google | $2/M | - | $0.2/M | $12/M |
| Gemini 3 Pro Image Preview | Google | $2/M | - | $0.2/M | $12/M |
| Gemini 3.5 Flash | Google | $1.5/M | - | $0.15/M | $9/M |
| Gemini 3.5 Flash Lite | Google | $0.3/M | - | $0.03/M | $2.5/M |
| Gemini 3.6 Flash | Google | $1.5/M | - | $0.15/M | $7.5/M |
| Gemini 3.7 Flash | Google | $0.75/M | - | $0.075/M | $3.75/M |
| GLM 5.2 | Z.ai | $1.4/M | - | $0.26/M | $4.4/M |
| GLM 5.3 | Z.ai | $1.4/M | - | $0.26/M | $4.4/M |
| GLM 5.3 Flash | Z.ai | $0.15/M | - | $0.029/M | $0.5/M |
| Kimi K2.7 Code | Moonshot | $0.95/M | - | $0.19/M | $4/M |
| Kimi K3 | Moonshot | $3/M | - | $0.3/M | $15/M |
| Muse Spark 1.3 | Meta | $1.25/M | - | $0.15/M | $4.25/M |

## Notes

- Plans: Free (Agent and Chat, limited usage). Plus: Agent with Grok Build's own models (Grok 4.7, Grok 4.6, Grok 4.5, and Composer 2.5) at fixed settings (Fast off, effort medium, Grok 4.7 on the 256k context window), plus Grok Chat, Voice, Imagine, Build, and Grok API access; no Auto, Cloud Agents, Automations, Bugbot, Origin, third-party models, or your own API keys. Premium: everything in Plus with 4x usage, adding Cloud Agents and Automations, code hosting on Origin, code review with Bugbot, third-party models at API list price, and Grok Bot. Super: 15x Plus usage and priority model access at peak times. Ultra: 50x Plus usage and earliest access to new products and models. Pro, Pro+, Ultra, Start, and Teams Standard or Premium seats are legacy plans (two monthly usage pools and on-demand usage). See The X Subscription pricing (https://docs.grok.com/x-subscription/pricing) for prices.
- Included usage: one weekly pool for included models, shared across Agent in the editor, the Grok Build TUI, Cloud Agents, Grok Bot, and the Grok apps; models draw at different rates. Remaining usage is shown in editor settings and under **Usage** at grok.com/dashboard. The Grok API is billed separately and doesn't draw from the pool.
- On Teams and Enterprise, Grok Build Router picks among included and third-party models for each Balance or Intelligence request.
- Third-party models: available on Premium and above at API list price from the first request, paid from prepaid credit. Opting in to regional data residency incurs a 10% uplift on model pricing for eligible models.
- Top-ups and spending caps: prepaid credit pays for third-party models and for included models beyond the weekly pool; **Auto Top-up** and a **monthly additional usage limit** are managed under **Additional usage credits** at grok.com/dashboard/billing. When the weekly pool runs out: wait for the reset, use prepaid credit, or upgrade; requests are never downgraded in quality or speed.
- Teams: priced per seat (Premium, Super, or Ultra seats; Plus isn't available for teams); adds centralized billing, team marketplace, usage analytics, privacy mode enforcement, custom Chat data retention, and SAML/OIDC SSO. Enterprise adds pooled usage across Grok and Grok Build, invoicing, SCIM, granular spend controls, and advanced security controls.
- Grok Build Token Rate: on Teams and Enterprise, eligible third-party requests include $0.25 per million tokens on top of model API pricing for additional usage and BYOK usage (input, output, and cached tokens), when you select an eligible third-party model or Router (Balance or Intelligence) routes to one. It does not apply to included models (including Grok and Composer), Cost mode requests, individual plans, or third-party models whose cache-read price is strictly below $0.10 per million tokens across every pricing tier (also with your own API key).
- Auto modes: Cost (classic Auto; bills as an included-model request from the weekly pool), Balance, and Intelligence (bill at the routed model's list price on Teams and Enterprise with Router on; individual plans have Cost mode only).
- Legacy request-based pricing: Max Mode is available only on legacy request-based plans; it extends a model's context window and is billed at the model's API rate plus 20%. Hobby, Start, Pro, Pro+, Ultra, and Teams Standard and Premium seats continue for existing customers (see legacy plans page).
- The snippet is the model-parameter syntax from the subagents page; `composer-2.5[fast=false]` selects the standard (non-fast) Composer 2.5 variant, which corresponds to the Composer 2.5 row rather than Composer 2.5 (Fast) in the included-models table.
- Models are hosted by the model provider, a trusted partner, or Grok Build (sub-processor list at trust.cursor.com/subprocessors). Pricing terms: cursor.com/terms/pricing. The source text still contains Cursor names and URLs. Prices, model IDs and plan names are transcribed as in the source and not normalized.
- Distinct from Claude Code, OpenAI Codex, and OpenCode pricing and plans; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/models-and-pricing (retrieved 2026-12-07)

### Grok 4.5

Grok 4.5 is a joint model from SpaceXSI for long-running tasks across software engineering and knowledge work. It combines the Grok base with continued training on trillions of tokens of Grok Build data and reinforcement learning on difficult, realistic problems.

| Property | Value |
| --- | --- |
| Model ID | grok-4.5 |
| Context window | 256k |
| Max context | - |
| Provider | SpaceXSI |
| Capabilities | agent, thinking |
| Speed | medium |
| Cost | medium |
| Intelligence | frontier |

Pricing (per million tokens):

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Grok 4.5 (SpaceXSI) | $2/M | - | $0.5/M | $6/M |
| Grok 4.5 (Fast) (SpaceXSI) | $4/M | - | $1/M | $18/M |

- Grok Build recommends Grok 4.7 for stronger self-verification and longer-running work; Grok 4.5 remains available.
- Strengths: long-running tasks that require using tools, checking results, recovering from mistakes, and adjusting its approach; broad knowledge across software engineering, data science, finance, research, legal work, and other computer-based tasks; solves multistep tasks in under half the steps of comparable frontier models.
- Effort levels: high (the default), medium, and low. On Plus and on the legacy Start plan (India only), Grok 4.5 is fixed at medium effort in non-fast mode; effort switching and Fast mode are available on Premium and higher and on the legacy Pro, Pro+, and Ultra plans.
- Tools: all agent tools in the Agents Window (search files and folders, web, read files, edit files, run shell commands, browser, image generation, ask questions, fetch rules).
- Pricing: draws from the weekly pool of included models alongside Grok 4.7, Grok 4.6, and Composer 2.5; on legacy plans from the monthly included models pool.
- Distinct from Claude Code, OpenAI Codex, and OpenCode models; this section describes a Grok Build model entry. The source text still contains Cursor names in the wider docs.
- Source: https://docs.grok.com/build/agents-window/models/grok-4-5 (retrieved 2026-12-07)

### Grok 4.6

Grok 4.6 is a frontier model from SpaceXSI for complex coding and knowledge work. It builds on Grok 4.5 with improved instruction following and long-horizon agentic work.

| Property | Value |
| --- | --- |
| Model ID | grok-4.6 |
| Context window | 256k |
| Max context | - |
| Provider | SpaceXSI |
| Capabilities | agent, thinking |
| Speed | medium |
| Cost | medium |
| Intelligence | frontier |

Pricing (per million tokens):

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Grok 4.6 (SpaceXSI) | $2/M | - | $0.5/M | $6/M |
| Grok 4.6 (Fast) (SpaceXSI) | $4/M | - | $1/M | $12/M |

- Grok Build recommends Grok 4.7 for stronger self-verification and longer-running work; Grok 4.6 remains available.
- Strengths: long-running tasks that require using tools, checking results, and adjusting its approach; works across code, documents, spreadsheets, and PDFs; follows detailed instructions more reliably than Grok 4.5.
- Effort levels: xhigh, high (default), medium, and low. Fast is the default speed tier on Premium and higher and on the legacy Pro, Pro+, and Ultra plans. On Plus and on the legacy Start plan (India only), Grok 4.6 is fixed at medium effort at standard speed.
- Tools: all agent tools in the Agents Window (search files and folders, web, read files, edit files, run shell commands, browser, image generation, ask questions, fetch rules).
- Pricing: draws from the weekly pool of included models alongside Grok 4.7, Grok 4.5, and Composer 2.5; on legacy plans from the monthly included models pool. Standard speed: $2/M input, $0.50/M cached input, $6/M output; Fast: $4/M input, $1/M cached input, $12/M output. Enabling Grok 4.6 is a requirement for Grok Build Router to work on Enterprise plans.
- Distinct from Claude Code, OpenAI Codex, and OpenCode models; this section describes a Grok Build model entry.
- Source: https://docs.grok.com/build/agents-window/models/grok-4-6 (retrieved 2026-12-07)

### Gemini 4 Carbon

Gemini 4 Carbon is Google's most capable Gemini model. Use it for complex software engineering, long agentic coding tasks, and document-heavy work. For faster, lower-cost everyday work the source points to Gemini 4 Hydrogen.

| Property | Value |
| --- | --- |
| Model ID | gemini-4-carbon |
| Context window | 200k |
| Max context | 1M |
| Provider | Google |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | high |
| Intelligence | frontier |

Pricing (per million tokens):

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Gemini 4 Carbon (Google) | $4/M | - | $0.2/M | $20/M |

- Strength: clear, plain explanations; it describes its changes and reasoning directly, without padding.
- Effort levels: high, medium (the default), and low.
- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool.
- This is a model offered in Grok Build, distinct from the Gemini API (google-gemini-api skill) and Gemini CLI.
- Source: https://docs.grok.com/build/agents-window/models/gemini-4-carbon (retrieved 2026-12-07)

### Muse Wonder

Muse Wonder is Meta's flagship model and the successor to Muse Spark 1.3 in Grok Build. It is built for agentic coding: long tool-use chains, multi-step debugging, and large-repository work.

| Property | Value |
| --- | --- |
| Model ID | muse-wonder-1.0 |
| Context window | 300k |
| Max context | 1M |
| Provider | Meta |
| Capabilities | agent, thinking, images |
| Speed | medium |
| Cost | high |
| Intelligence | frontier |

Pricing (per million tokens):

| Model | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Muse Wonder (Meta) | $4/M | - | $0.2/M | $20/M |

- Teams and Enterprise admins who configured model access before Meta was available need to enable the Meta provider before Muse Wonder appears for their members.
- Strengths: six effort levels (minimal, low, medium, high (the default), extra high, and max); 300k token context window, or 1M in Max Mode at the same per-token rates; image input, including screenshots returned by tools.
- Tools: all agent tools in the Agents Window.
- Pricing: third-party model, billed from prepaid credit on The X Subscription; on legacy plans it draws from the Other Models pool. Prompts bill at the base per-token rates, including in Max Mode above 300k tokens; cached input is $0.20/M; no long-context multiplier and no cache-write charge.
- Data retention: runs under Grok Build's standard provider terms; see Meta's zero data retention policy (https://dev.meta.ai/help/policies-and-privacy/zero-data-retention) and Grok Build's data use overview (https://cursor.com/data-use).
- Source inconsistency: the Muse Wonder page says it has a 1M context window "in Max Mode at the same per-token rates", while the models and pricing page says "Max Mode is available only on legacy request-based plans" and "is billed at the model's API rate plus 20%"; both are kept as written.
- This is a model offered in Grok Build, distinct from Meta Muse Code (meta-muse-code skill).
- Source: https://docs.grok.com/build/agents-window/models/muse-wonder (retrieved 2026-12-07)

## Related

- [Grok Build Router](./grok-build-router.md)
- [AWS Bedrock](./aws-bedrock.md)
- [Grok 4.7](./grok-4-7.md)
